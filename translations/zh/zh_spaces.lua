-- zh_spaces.lua: a space between two Chinese characters is removed (ZH-P, 2026-11-26).
-- In Chinese text a source line break between two characters (and any typed space there) would
-- otherwise print as a Latin interword space ("换行 出现"). Only the interword glue of a space is
-- removed, and only when the nearest glyphs on both sides are CJK (ideographs, CJK punctuation,
-- fullwidth forms); spaces next to Latin letters, digits or math stay (W3C clreq leaves that space to
-- the typesetter; the book keeps the source's). Loaded by opchem-zh.sty; babel's own CJK line
-- breaking (zh-Hans ini, linebreaking = c) is not touched.
-- The head of a list is never removed (a removed space has a glyph before it), so strip may work in
-- place.
local GLYPH, GLUE, PENALTY, KERN = node.id("glyph"), node.id("glue"), node.id("penalty"), node.id("kern")

local function cjk(c)
  return c and ((c >= 0x2E80 and c <= 0x9FFF) or (c >= 0xF900 and c <= 0xFAFF)
             or (c >= 0xFE30 and c <= 0xFE4F) or (c >= 0xFF00 and c <= 0xFFEF)
             or (c >= 0x20000 and c <= 0x3FFFF))
end

local function near(n, forward)
  n = forward and n.next or n.prev
  while n do
    if n.id == GLYPH then return n.char end
    if n.id ~= PENALTY and n.id ~= KERN and not (n.id == GLUE and n.subtype == 0 and n.width == 0) then
      return nil
    end
    n = forward and n.next or n.prev
  end
  return nil
end

-- B3 (build check 2026-11-26, ZH-F): a justified line with an unbreakable item after it (a long
-- inline formula, a path) spread its stretch over every pair of Chinese characters (babel's
-- intraspace 0 .1 0: 0.1 em per pair), so the whole line looked letter-spaced. A typed space at a
-- boundary between Chinese and Latin, a digit or a formula (exactly one side Chinese) now stretches
-- BOUNDARY times its width, so that a loose line opens at those boundaries first and the Chinese
-- characters stay closer to solid. Spaces between two Latin words or inside \en{...} are unchanged.
-- Reversed by ZH-F3, 2026-11-26 (OS: wide gaps around the numbers, "它是由 195 K 到 420 K 之间"; ZH-06,
-- B3): BOUNDARY was 1.6 (0.4 em of stretch per boundary space, four times a pair of characters).
-- Now a boundary space gets 0.4 times its width as stretch, 0.1 em in Termes, the same as one pair of
-- Chinese characters (babel's intraspace, unchanged), and never more: with about 30 pairs and 3
-- boundaries in a line, the glue between Chinese characters takes about nine tenths of the
-- justification. Measured with tools/loose_lines_zh.py (pilot_fixes3.md): 0.2 shrinks the wide
-- boundary gaps further but letter-spaces lines with few characters (P10.23 solution 0.56 em).
local BOUNDARY = 0.4
local removed, widened = 0, 0
local function strip(head)
  local n = head
  while n do
    local nx = n.next
    -- 13 spaceskip, 14 xspaceskip: the glue of a typed space (tested: a space is 13; \quad and
    -- \hskip are 0 and stay)
    if n.id == GLUE and (n.subtype == 13 or n.subtype == 14) then
      local a, b = cjk(near(n, false)), cjk(near(n, true))
      if a and b then
        head = node.remove(head, n)
        node.free(n)
        removed = removed + 1
      elseif (a or b) and n.stretch_order == 0 then
        n.stretch = BOUNDARY * n.width
        widened = widened + 1
      end
    end
    n = nx
  end
  return head
end

-- Run in babel's "hyphenate" stage, before babel's CJK line breaking (Babel.cjk_linebreak), which
-- then puts its own break glue (zero width, also subtype 13) between the two characters. A filter in
-- pre_linebreak_filter would come after babel and remove babel's glue too (luababel.def, babel 26.15).
-- Needs babel loaded first (opchem-zh.sty loads this after its \babelprovide).
Babel.linebreaking.add_before(function(head) strip(head) end, 1)
luatexbase.add_to_callback("stop_run", function()
  texio.write_nl("log", string.format("zh_spaces.lua: %d spaces between Chinese characters removed, "
    .. "%d Chinese-Latin boundary spaces given %.1f times their width as stretch", removed, widened, BOUNDARY))
end, "opchem.zh.spaces.report")
