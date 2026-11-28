--[[ opchem-mathgroup.lua: MathML grouping of delimited bases in the tagged print edition (D49).

PC-212 (pass 11), decided D49 by OS on 2026-11-21, built and tried on Chapter 2 the same day.
In (a+b)^2, [NO]_0^2 and |psi|^2 TeX attaches the script to the closing delimiter, and luamml
writes what TeX has: <mo>(</mo>...<msup><mo>)</mo><mn>2</mn></msup>, the square of a parenthesis.
The HTML edition (LaTeXML) groups these right. Grouping in the source, {(a+b)}^2, fixes the
MathML but changes the print: the group is set as a box whose spacing cannot stretch or shrink
with the line (seen in the Chapter 2 trial).

This file fixes the MathML without any source edit and without changing the print. Two filters run
on every formula in the pre_mlist_to_hlist_filter callback, around luamml's conversion:
  before luamml.to_mathml: each closing delimiter (a close noad, or a bar | or ||) that carries a
    subscript or superscript is matched with its opening delimiter in the same list; the open ...
    close run moves into a new ordinary noad, which takes over the scripts; luamml then writes
    <msup><mrow><mo>(</mo>...<mo>)</mo></mrow><mn>2</mn></msup>;
  after luamml.to_mathml: every such noad is taken apart again, the scripts go back on the
    closing delimiter, and TeX typesets exactly the original list.
The glyph nodes are never copied or replaced, so the marked content luamml assigned to them stays.
\left( ... \right)^2 needs nothing: TeX already makes it one inner noad. Loaded by opchem-print.sty.
--]]
-- (for a comparison build without the filter: set OPCHEM_NO_MATHGROUP=1 in the environment)
if os.getenv('OPCHEM_NO_MATHGROUP') then return end
local direct = node.direct
local todirect, tonode = direct.todirect, direct.tonode
local getid, getsubtype, getnext, getprev = direct.getid, direct.getsubtype, direct.getnext, direct.getprev
local getfield, setfield = direct.getfield, direct.setfield
local getlist, setlist = direct.getlist, direct.setlist
local getnucleus, setnucleus = direct.getnucleus, direct.setnucleus
local getsub, getsup, setsub, setsup = direct.getsub, direct.getsup, direct.setsub, direct.setsup
local setlink, setnext, setprev = direct.setlink, direct.setnext, direct.setprev
local new, free = direct.new, direct.free

local noad_t, sub_mlist_t, math_char_t = node.id'noad', node.id'sub_mlist', node.id'math_char'
local accent_t, radical_t, fraction_t, choice_t = node.id'accent', node.id'radical', node.id'fraction', node.id'choice'
local fence_t = node.id'fence'

local noad_sub = {}
for k, v in pairs(node.subtypes('noad')) do noad_sub[v] = k end
local OPEN, CLOSE, ORD = noad_sub.opening or noad_sub.open, noad_sub.closing or noad_sub.close, noad_sub.ord or 0

local wrappers = {}  -- wrapper noads made by group(), undone by ungroup()

-- the character of a noad whose nucleus is one math char, or nil
local function char_of(n)
  local nuc = getnucleus(n)
  if nuc and getid(nuc) == math_char_t then return getfield(nuc, 'char') end
end

local function is_bar(n)
  local c = getid(n) == noad_t and char_of(n)
  return c == 0x7C or c == 0x2016 or c == 0x2223 or c == 0x2225
end

local process

local function process_kernel(n, field)
  local k = getfield(n, field)
  if k and getid(k) == sub_mlist_t then
    setlist(k, process(getlist(k)))
  end
end

-- the opening partner of the closing delimiter c, searching back in its list
local function find_open(c)
  if is_bar(c) then
    local p = getprev(c)
    while p do
      if is_bar(p) then
        if getsub(p) or getsup(p) then return nil end
        return p
      end
      p = getprev(p)
    end
    return nil
  end
  local depth, p = 0, getprev(c)
  while p do
    if getid(p) == noad_t then
      local st = getsubtype(p)
      if st == CLOSE then
        depth = depth + 1
      elseif st == OPEN then
        if depth == 0 then return p end
        depth = depth - 1
      end
    end
    p = getprev(p)
  end
  return nil
end

function process(head)
  local n = head
  while n do
    local id = getid(n)
    if id == noad_t or id == accent_t or id == radical_t then
      process_kernel(n, 'nucleus'); process_kernel(n, 'sub'); process_kernel(n, 'sup')
    elseif id == fraction_t then
      process_kernel(n, 'num'); process_kernel(n, 'denom')
    elseif id == choice_t then
      for _, f in ipairs{'display', 'text', 'script', 'scriptscript'} do
        local l = getfield(n, f)
        if l then setfield(n, f, process(l)) end
      end
    end
    local nxt = getnext(n)
    if id == noad_t and (getsub(n) or getsup(n)) and (getsubtype(n) == CLOSE or is_bar(n)) then
      local o = find_open(n)
      if o then
        -- move o .. n into a new ord noad that carries n's scripts
        local before = getprev(o)
        local w = new(noad_t, ORD)
        local k = new(sub_mlist_t)
        setsub(w, getsub(n)); setsup(w, getsup(n))
        setsub(n, nil); setsup(n, nil)
        if before then setlink(before, w) else setprev(w, nil); head = w end
        setlink(w, nxt)
        setprev(o, nil); setnext(n, nil)
        setlist(k, o)
        setnucleus(w, k)
        wrappers[w] = n
      end
    end
    n = nxt
  end
  return head
end

local function ungroup(head)
  if not next(wrappers) then return head end
  local function walk(h)
    local n = h
    while n do
      local id = getid(n)
      local nxt = getnext(n)
      if id == noad_t or id == accent_t or id == radical_t then
        for _, f in ipairs{'nucleus', 'sub', 'sup'} do
          local k = getfield(n, f)
          if k and getid(k) == sub_mlist_t then setlist(k, walk(getlist(k))) end
        end
      elseif id == fraction_t then
        for _, f in ipairs{'num', 'denom'} do
          local k = getfield(n, f)
          if k and getid(k) == sub_mlist_t then setlist(k, walk(getlist(k))) end
        end
      elseif id == choice_t then
        for _, f in ipairs{'display', 'text', 'script', 'scriptscript'} do
          local l = getfield(n, f)
          if l then setfield(n, f, walk(l)) end
        end
      end
      local close = wrappers[n]
      if close then
        wrappers[n] = nil
        local k = getnucleus(n)
        local first = getlist(k)
        setsub(close, getsub(n)); setsup(close, getsup(n))
        setsub(n, nil); setsup(n, nil)
        local before = getprev(n)
        if before then setlink(before, first) else setprev(first, nil); h = first end
        setlink(close, nxt)
        setlist(k, nil)
        setnucleus(n, nil)
        free(k); free(n)
      end
      n = nxt
    end
    return h
  end
  return walk(head)
end

luatexbase.add_to_callback('pre_mlist_to_hlist_filter', function(mlist, style)
  return tonode(process(todirect(mlist)))
end, 'opchem.group_fences')
luatexbase.add_to_callback('pre_mlist_to_hlist_filter', function(mlist, style)
  return tonode(ungroup(todirect(mlist)))
end, 'opchem.ungroup_fences')
luatexbase.declare_callback_rule('pre_mlist_to_hlist_filter', 'opchem.group_fences', 'before', 'luamml.to_mathml')
luatexbase.declare_callback_rule('pre_mlist_to_hlist_filter', 'luamml.to_mathml', 'before', 'opchem.ungroup_fences')
luatexbase.declare_callback_rule('pre_mlist_to_hlist_filter', 'opchem.ungroup_fences', 'before', 'luamml.mathflatten')
