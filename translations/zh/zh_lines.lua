-- Line check of the Chinese builds (ZH-P, 2026-11-26; loaded by opchem-zh.sty when OPCHEM_ZH_LINES
-- names the output file, as build_zh.ps1 sets it; smoke/check_lines.lua is the smoke-test copy).
-- After line breaking, every line of a paragraph is checked: a line must not start with a closing
-- mark (。，、；：！？）》」』”’ …) and must not end with an opening mark (（《「『“‘).
-- Writes $OPCHEM_ZH_LINES (one line per typeset line: first and last character) and prints a summary
-- to the log at the end of the run ("ZH line check: N lines, M bad").
local GLYPH = node.id("glyph")
local HLIST = node.id("hlist")
local VLIST = node.id("vlist")
local MATH = node.id("math")
local bad_start = {}
for _, c in utf8.codes("。，、；：！？）》」』”’…·．,.;:!?)]}％") do bad_start[c] = true end
local bad_end = {}
for _, c in utf8.codes("（《「『“‘([{") do bad_end[c] = true end

local nlines, nbad, out = 0, 0, {}

local function first_char(head, forward)
  local n = forward and head or node.tail(head)
  while n do
    if n.id == GLYPH then return n.char end
    if n.id == MATH then return 0x24 end         -- "$": a formula
    if (n.id == HLIST or n.id == VLIST) and n.head then
      local c = first_char(n.head, forward)
      if c then return c end
    end
    if forward then n = n.next else n = n.prev end
  end
  return nil
end

local function is_cjk(c)
  return c and ((c >= 0x3000 and c <= 0x9FFF) or (c >= 0xFF00 and c <= 0xFFEF) or c == 0x201C or c == 0x201D)
end

luatexbase.add_to_callback("post_linebreak_filter", function(head)
  local para = {}
  for line in node.traverse_id(HLIST, head) do
    if line.subtype == 1 and line.head then      -- a line of a paragraph
      local a, z = first_char(line.head, true), first_char(line.head, false)
      para[#para + 1] = {a, z}
    end
  end
  -- only paragraphs that hold Chinese text
  local cjk = false
  for _, l in ipairs(para) do if is_cjk(l[1]) or is_cjk(l[2]) then cjk = true end end
  if cjk then
    for i, l in ipairs(para) do
      nlines = nlines + 1
      local a, z = l[1], l[2]
      local flag = ""
      if i > 1 and a and bad_start[a] then flag = flag .. " BAD-START"; nbad = nbad + 1 end
      if i < #para and z and bad_end[z] then flag = flag .. " BAD-END"; nbad = nbad + 1 end
      out[#out + 1] = string.format("%4d  %s ... %s%s", nlines, a and utf8.char(a) or "-", z and utf8.char(z) or "-", flag)
    end
  end
  return true
end, "opchem.zh.linecheck")

luatexbase.add_to_callback("stop_run", function()
  local f = io.open(os.getenv("OPCHEM_ZH_LINES") or "zh_lines.txt", "w")
  if f then f:write(table.concat(out, "\n") .. "\n"); f:close() end
  texio.write_nl("term and log", string.format("ZH line check: %d lines, %d bad", nlines, nbad))
end, "opchem.zh.linecheck.report")
