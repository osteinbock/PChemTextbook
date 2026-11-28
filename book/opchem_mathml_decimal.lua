-- opchem_mathml_decimal.lua: one MathML token for a decimal number, for every edition (2026-11-26).
-- Moved here from translations/zh/zh_mathml_decimal.lua (ZH-F2, review ZH-03); loaded by opchem-print.sty,
-- so the English print build and every translation wrapper get it. What it does and why:
-- luamml 0.9.3 turns every math "." into an operator (always_mo in luamml-convert.lua), so 286.0 in a
-- formula became <mn>286</mn><mo>.</mo><mn>0</mn> in the PDF's MathML structure elements and in the
-- MathML files (224 in the 10.4 pilot). Its own rule that joins a "." or "," between digits into the
-- number (maybe_to_mn) is reached only by the comma, which is why the decimal-comma builds have none.
-- This file wraps luamml-convert's process(), which luamml-tex.lua reads once when luamml.sty loads at
-- \begin{document}, so it must run before that (opchem-print.sty loads it in the preamble). After each formula is
-- converted it joins every sibling run mn, mo["."], mn (the second mn may be the base of an msub,
-- msup or msubsup: 1.5^2) into one mn, with the glyph nodes of all three, so the structure element
-- writer puts the three in one marked-content sequence. A "." that is not between two digit tokens
-- (a full stop after a formula, .888) is left as it is. The printed page does not change.
-- Loading it twice is harmless: the guard below makes the second load a no-op.
if OPCHEM_MATHML_DECIMAL then return OPCHEM_MATHML_DECIMAL end
local conv = require("luamml-convert")
local M = {joined = 0}

local function digit_mn(t)
  if type(t) ~= "table" or t[0] ~= "mn" or t[":struct"] or t[":structnum"] or not t[":nodes"] then
    return false
  end
  for i = 1, #t do
    if type(t[i]) ~= "string" then return false end
  end
  return #t > 0
end

local function point_mo(t)
  return type(t) == "table" and t[0] == "mo" and #t == 1 and t[1] == "." and t[":nodes"]
    and not t[":struct"] and not t[":structnum"]
end

local SCRIPTS = {msub = true, msup = true, msubsup = true}

local function join(tree)
  if type(tree) ~= "table" then return end
  local i = 1
  while i <= #tree - 2 do
    local a, b, c = tree[i], tree[i + 1], tree[i + 2]
    local target = c
    if type(c) == "table" and SCRIPTS[c[0]] then target = c[1] end
    local last = digit_mn(a) and a[#a]
    if last and last:match("%d$") and point_mo(b) and digit_mn(target) and target[1]:match("^%d") then
      local strings, nodes = {}, {}
      for _, s in ipairs(a) do strings[#strings + 1] = s end
      strings[#strings + 1] = "."
      for _, s in ipairs(target) do strings[#strings + 1] = s end
      for _, part in ipairs({a, b, target}) do
        for _, n in ipairs(part[":nodes"]) do nodes[#nodes + 1] = n end
      end
      for k = #target, 1, -1 do target[k] = nil end
      for k, s in ipairs(strings) do target[k] = s end
      target[":nodes"] = nodes
      table.remove(tree, i)        -- a
      table.remove(tree, i)        -- b; c (or its script element) is now tree[i]
      M.joined = M.joined + 1
    else
      i = i + 1
    end
  end
  for k = 1, #tree do
    if type(tree[k]) == "table" then join(tree[k]) end
  end
end

local process = conv.process
conv.process = function(...)
  local xml, core = process(...)
  join(xml)
  return xml, core
end

luatexbase.add_to_callback("stop_run", function()
  texio.write_nl("term and log", "MathML decimals: " .. M.joined .. " joined into one mn")
end, "opchem.mathml.decimal.report")

OPCHEM_MATHML_DECIMAL = M
return M
