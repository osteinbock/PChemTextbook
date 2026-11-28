--[[ opchem-isotope.lua: MathML structure of \isotope{A}{X} in the tagged print edition (luamml).

PC-335, OS decision of 2026-11-15 (one isotope macro for the whole book), built 2026-11-21.
\isotope{35}{Cl} typesets {}^{35}\mathrm{Cl} as one math group. Converted as it stands, luamml
writes the mass number as a superscript on an empty base, <msup><mrow/><mn>35</mn></msup><mi>Cl</mi>,
and inside H^{35}Cl the old source even attached it to the H. This filter rewrites the group's
MathML as a prescript of the element, the structure the HTML edition (LaTeXML) already writes:

  <mmultiscripts><mi>Cl</mi><mprescripts/><none/><mn>35</mn></mmultiscripts>

The leaf elements are luamml's own (they keep their link to the glyphs, so every glyph stays
tagged); only the grouping changes. Loaded by opchem-print.sty.
--]]
local finish = require'luamml-flattened-mathgroup'.finish
local properties = node.get_properties_table()

local function is_empty_mrow(t)
  return type(t) == 'table' and t[0] == 'mrow' and #t == 0
end

-- mml is the converted group: an mrow whose first child is msup(empty base, mass number)
local function isotope_filter(mml, core)
  if type(mml) ~= 'table' or mml[0] ~= 'mrow' or #mml < 2 then
    return mml, core
  end
  local sup = mml[1]
  if type(sup) ~= 'table' or sup[0] ~= 'msup' or not is_empty_mrow(sup[1]) then
    return mml, core
  end
  local base
  if #mml == 2 then
    base = mml[2]
  else
    base = {[0] = 'mrow'}
    for i = 2, #mml do base[#base + 1] = mml[i] end
  end
  return {[0] = 'mmultiscripts', base, {[0] = 'mprescripts'}, {[0] = 'none'}, sup[2]}, core
end

local func = luatexbase.new_luafunction'__opchem_isotope_end:'
token.set_lua('__opchem_isotope_end:', func, 'protected')
lua.get_functions_table()[func] = function()
  local marked = finish()
  local nucleus = marked and marked.nucleus
  if not nucleus then
    tex.error'opchem: \\isotope could not mark its math group'
    return
  end
  local props = properties[nucleus]
  if not props then
    props = {}
    properties[nucleus] = props
  end
  props.mathml_filter = isotope_filter
end
