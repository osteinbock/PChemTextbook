-- zh_punct.lua: Chinese punctuation shared with Latin text from the Chinese font (ZH-P, 2026-11-26).
-- The quotation marks “ ” ‘ ’, the em dash — (two make the Chinese 破折号 ——), the ellipsis … (two make
-- ……) and the interpunct · have one code point in Chinese and English. TeX Gyre Termes and Heros have
-- them, so the Noto SC fallback never fires and Chinese text got narrow Latin forms (ZH-N, research_norms.md
-- §4, technical note). Here each such glyph outside English text takes the Noto SC face of its font
-- (serif or sans, regular or bold; italic -> sans, as opchem-zh.sty) at the same size; in \en{...}
-- (babel locale american) and in math the Latin forms stay.
-- Runs in babel's hyphenate stage (Babel.linebreaking.add_before), before luaotfload shapes the text.
-- Loaded by opchem-zh.sty after babel.
local GLYPH = node.id("glyph")
local DIR = "<tools>/fonts/noto-cjk/"
local CHARS = {[0x201C] = true, [0x201D] = true, [0x2018] = true, [0x2019] = true,
               [0x2014] = true, [0x2026] = true, [0x00B7] = true}
local M = {switched = 0}
local ids, kind = {}, {}

local function face_of(fid)
  -- which Noto face matches a font: from its name (Termes or Heros; bold, italic)
  local k = kind[fid]
  if k ~= nil then return k end
  local f = font.getfont(fid)
  k = false
  if f then
    local name = ((f.fullname or "") .. " " .. (f.name or "") .. " " .. (f.psname or "")):lower()
    local bold = name:find("bold") ~= nil
    local italic = name:find("italic") ~= nil
    if name:find("heros") or italic then
      k = bold and "NotoSansSC-Bold.otf" or "NotoSansSC-Regular.otf"
    elseif name:find("termes") and not name:find("math") then
      k = bold and "NotoSerifSC-Bold.otf" or "NotoSerifSC-Regular.otf"
    end
  end
  kind[fid] = k
  return k
end

local function noto(face, size)
  local key = face .. "@" .. size
  local id = ids[key]
  if id then return id end
  local spec = "[" .. DIR .. face .. "]:mode=node;script=hani;language=ZHS;"
  -- as luaotfload-fallback.lua defines its fallback fonts
  local res = luaotfload.define_font(spec, size)
  if type(res) == "table" then
    id = font.define(res)
    fonts.definers.register(res, id)
  else
    id = res
  end
  ids[key] = id
  return id
end

local function switch(head)
  for n in node.traverse_id(GLYPH, head) do
    -- the glyph's babel locale (attribute Babel.attr_locale) must break lines the CJK way; the
    -- \language number cannot tell: Chinese and English text both carry 0 (tested 2026-11-26)
    local props = Babel.locale_props[node.get_attribute(n, Babel.attr_locale) or -1] or {}
    if CHARS[n.char] and props.linebreak == "c" and n.subtype < 256 then
      local face = face_of(n.font)
      if face then
        local f = font.getfont(n.font)
        n.font = noto(face, f.size)
        M.switched = M.switched + 1
      end
    end
  end
end

Babel.linebreaking.add_before(function(head) switch(head) end)
luatexbase.add_to_callback("stop_run", function()
  texio.write_nl("log", string.format("zh_punct.lua: %d quotation marks, dashes, ellipses and interpuncts "
    .. "set in the Chinese font", M.switched))
end, "opchem.zh.punct.report")
opchemzh_punct = M
