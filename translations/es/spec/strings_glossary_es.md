# Fixed Spanish vocabulary for script-generated text (strings_glossary_es.md)

Version 0.3 (2026-11-24). Changes from 0.2: rows tied to an OS item are approved (OS 5, 7, 9, 13 decided by OS; the others by the item's recommendation, adopted on OS's "I trust you", 2026-11-24). Changes from 0.1: status words follow term base 0.2 ("locked" became
"approved"); "Scaled time" is "Tiempo escalado" (the English definitions in 11.3 make time scaled, not always
dimensionless); the Part V title follows OS item 29 in `checks/os_review_es.md`. Companion to `termbase_es_book.md` and `estilo_es.md` §11. It fixes the words
that the figure-string modules (`translations/es/strings/chNN_SS.py`, to be made on the German model in
`translations/de/strings/`) put into axis titles, legends, TikZ labels, CSV heads, alt texts and long descriptions, so
that every figure says what the text says. Where a word here and a term-base row disagree, the term base wins and this
file is corrected.

How the list was made: the English strings were mined from the string literals of `book/compute/**/*.py` (4,136
literals with words; most frequent openings "The horizontal axis" 87, "Graph of the" 22, "The solid curve" 28, "The
dashed curve" 17, "The vertical axis" 12, "Panel (a)/(b) plots/shows" 24; most frequent axis words below), and the shared
German table `translations/de/strings/common.py` was used as the checklist of recurring labels. Status: entries that copy
an approved term-base row are **approved**; the rest are **provisional** (standard Spanish, not checked against a source;
the native reviewer reads this file once). Entries tied to an open OS item say so.

## 0. Mechanics (same as German)

- Templates use `#0`, `#1`, … for the English numbers in order; each placeholder exactly once; no typed digits.
- Numbers come out in the build's format (point build: 12 400, 2.90, −1.7; comma build: 12 400, 2,90, −1,7). Inside
  `$…$` of a matplotlib label the comma build writes `{,}`.
- Percent: `#0 %` with a narrow no-break space (U+202F), not `#0%` (estilo_es R17, OS 19).
- Gender: a computed number word needs the agreeing form (*un*/*una*, *veintiún*/*veintiuna*); the strings module gives
  both, as German does for "eins".
- Spanish labels are about 20 percent longer than English: check every PNG preview for collisions (German build found 16
  label overlaps); break lines with `\n` before shortening a term.

## 1. Axis titles (quantity, symbol/unit)

Pattern: "Magnitud, *símbolo*/unidad", first word capitalized, quantity calculus unchanged.

| English | Spanish | Status |
| --- | --- | --- |
| Temperature, $T$/K | Temperatura, $T$/K | approved |
| Temperature, $T$/K (logarithmic scale) | Temperatura, $T$/K (escala logarítmica) | approved |
| Inverse temperature, #0 K/$T$ | Temperatura inversa, #0 K/$T$ | provisional |
| Celsius temperature | Temperatura Celsius | approved (CEM) |
| Reduced temperature / pressure | Temperatura reducida / presión reducida | approved |
| Pressure, $p$/bar | Presión, $p$/bar | approved |
| Volume, $V$/L | Volumen, $V$/L | approved |
| Molar volume, $V_\mathrm{m}$/(L mol$^{-1}$) | Volumen molar, $V_\mathrm{m}$/(L mol$^{-1}$) | approved |
| Compression factor, $Z$ | Factor de compresibilidad, $Z$ | approved |
| Second virial coefficient, $B$/(cm³ mol⁻¹) | Segundo coeficiente del virial, $B$/(cm³ mol⁻¹) | provisional (term base OPEN, native) |
| Amount density | Densidad molar | approved by the term base row "amount density (n/V)" (orchestrator, 2026-11-24) |
| Mole fraction of ethanol / benzene | Fracción molar de etanol / de benceno | approved |
| Molar heat capacity | Capacidad calorífica molar | approved |
| Molar entropy; Entropy of vaporization | Entropía molar; entropía de vaporización | approved |
| Vapor pressure | Presión de vapor | approved |
| Normal boiling point | Punto de ebullición normal | provisional |
| Chemical potential | Potencial químico | approved |
| Fugacity coefficient | Coeficiente de fugacidad | approved |
| Gibbs energy of the drop | Energía libre de Gibbs de la gota | approved (OS 7, decided by OS) |
| Radius of the drop | Radio de la gota | provisional |
| Molality of solute / of added salt | Molalidad del soluto / de la sal añadida | provisional |
| Square root of ionic strength | Raíz cuadrada de la fuerza iónica | approved (fuerza iónica) |
| Log of mean activity coefficient | Logaritmo del coeficiente de actividad medio | provisional |
| Extent of reaction | Grado de avance | approved (OS 24, recommendation adopted, OS: 'I trust you', 2026-11-24) |
| Equilibrium constant, ln $K$ | Constante de equilibrio, ln $K$ | approved |
| Ammonia mole fraction | Fracción molar de amoníaco | approved |
| Standard potential; Membrane potential | Potencial estándar; potencial de membrana | approved |
| Time, $t$/s; Time, $t$/h | Tiempo, $t$/s; Tiempo, $t$/h | approved |
| Scaled time; Diffusion time | Tiempo escalado; tiempo de difusión | provisional ("adimensional" only where the English says dimensionless) |
| Rate constant, ln[$k$/(cm³ molecule⁻¹ s⁻¹)] | Constante de velocidad, ln[$k$/(cm³ molécula⁻¹ s⁻¹)] | approved |
| Initial rate | Velocidad inicial | approved |
| Threshold energy | Energía umbral | provisional |
| Fractional coverage | Grado de recubrimiento, θ | term base OPEN (native) |
| Concentration, [A]/(mol L⁻¹) | Concentración, [A]/(mol L⁻¹) | approved |
| Distance from the starting layer | Distancia a la capa inicial | provisional |
| Energy, $E$/eV | Energía, $E$/eV | approved |
| Energy per mole | Energía por mol | provisional |
| Energy above the ground level / above the minimum | Energía sobre el nivel fundamental / sobre el mínimo | provisional |
| Potential energy | Energía potencial | approved |
| Effective potential | Potencial efectivo | approved |
| Ionization energy, $I$/eV | Energía de ionización, $I$/eV | approved |
| Wavelength, $\lambda$/nm; Wavelength in vacuum | Longitud de onda, $\lambda$/nm; longitud de onda en el vacío | approved |
| Wavenumber, $\tilde{\nu}$/cm⁻¹; Harmonic wavenumber | Número de onda, $\tilde{\nu}$/cm⁻¹; número de onda armónico | approved / provisional |
| Internuclear distance, $R$/pm | Distancia internuclear, $R$/pm | provisional (German "Kernabstand") |
| Distance from the nucleus, $r$/$a_0$ | Distancia al núcleo, $r$/$a_0$ | provisional |
| Position along the internuclear axis / along the string | Posición a lo largo del eje internuclear / de la cuerda | provisional |
| Probability density | Densidad de probabilidad | approved |
| Radial distribution | Distribución radial | approved |
| Bond length; Equilibrium bond length | Longitud de enlace; longitud de enlace en el equilibrio | approved |
| Dipole moment | Momento dipolar | approved |
| Atomic number; Orbital charge | Número atómico; carga del orbital | provisional |
| Number of basis functions | Número de funciones de base | approved |
| Molar absorption coefficient | Coeficiente de absorción molar | approved |
| Absorbance | Absorbancia | approved |
| Absorption / emission / excitation maximum | Máximo de absorción / de emisión / de excitación | provisional |
| Rotational constant; Centrifugal distortion | Constante rotacional; distorsión centrífuga | approved |
| Raman shift | Desplazamiento Raman | provisional |
| Vibrational level; Upper vibrational level | Nivel vibracional; nivel vibracional superior | provisional |
| Magnetic field | Campo magnético | approved |
| Time after the pulse | Tiempo tras el pulso | provisional |
| Fraction in the ground level / in the left half | Fracción en el nivel fundamental / en la mitad izquierda | provisional |
| Relative count; Relative level | Recuento relativo; nivel relativo | provisional |
| Rotational partition function; Rotational heat capacity | Función de partición rotacional; capacidad calorífica rotacional | approved |
| Energy over its mean | Energía relativa a su media | provisional |
| Viscosity ratio; Thermal conductivity | Cociente de viscosidades; conductividad térmica | provisional / approved |
| Critical temperature / pressure; Molar mass | Temperatura crítica / presión crítica; masa molar | approved |
| Angle from the straight-through direction | Ángulo respecto de la dirección sin desviar | provisional |
| Intensity (arbitrary units) | Intensidad (unidades arbitrarias) | provisional |

## 2. Legend, annotation and line words

| English | Spanish | Status |
| --- | --- | --- |
| measured / calculated | medido / calculado (agree with the noun: medida, medidos) | provisional |
| least-squares line | recta de mínimos cuadrados | approved |
| fitted line; fit | recta de ajuste; ajuste | approved |
| straight line | recta | term base OPEN (memory) |
| extrapolated / extended | extrapolada / prolongada | provisional |
| solid / dashed / dotted / dash-dot line | línea continua / discontinua / punteada / de trazo y punto | provisional (phrases research, memory) |
| solid / dashed / dotted curve | curva continua / discontinua / punteada | provisional |
| open / filled circles | círculos vacíos / círculos rellenos | term base OPEN (native) |
| squares, triangles, dots, markers | cuadrados, triángulos, puntos, marcadores | provisional |
| shaded band; shaded region | banda sombreada; región sombreada | provisional |
| arrow; double-headed arrow | flecha; flecha de doble punta | provisional |
| inset | recuadro (gráfica insertada) | provisional |
| panel (a), panel (b) | panel (a), panel (b) | provisional |
| left / right panel; upper / lower panel | panel izquierdo / derecho; panel superior / inferior | provisional |
| error bar | barra de error | approved |
| scale bar | barra de escala | provisional |
| legend | leyenda | provisional |
| range of the line | intervalo de la recta | provisional |
| ideal gas / real gas | gas ideal / gas real | approved |
| solid, liquid, gas, vapor | sólido, líquido, gas, vapor | approved |
| ice, water, steam | hielo, agua, vapor de agua | approved |
| triple point; critical point; supercritical fluid | punto triple; punto crítico; fluido supercrítico | approved |
| reactants, products | reactivos, productos | approved |
| transition state; activated complex | estado de transición; complejo activado | approved |
| energy profile | perfil de energía | term base (medium) |
| ground state / excited state | estado fundamental / estado excitado | provisional |
| ground level; upper / lower level | nivel fundamental; nivel superior / inferior | provisional |
| absorption, emission, fluorescence, phosphorescence | absorción, emisión, fluorescencia, fosforescencia | approved |
| internal conversion; intersystem crossing | conversión interna; cruce intersistemas | approved |
| bonding / antibonding / nonbonding orbital | orbital enlazante / antienlazante / no enlazante | approved (OS 22, recommendation adopted, OS: 'I trust you', 2026-11-24) |
| canister A, canister B | recipiente A, recipiente B | term base OPEN (memory) |
| model; theory; experiment | modelo; teoría; experimento | provisional |
| exact; approximation | exacto; aproximación | provisional |
| high-temperature limit; low-temperature limit | límite de alta temperatura; límite de baja temperatura | provisional |
| step 1, step −1 (mechanism) | etapa 1, etapa −1 | approved (OS 25, recommendation adopted, OS: 'I trust you', 2026-11-24) |
| Euler step | paso de Euler | provisional |
| half-life | semivida | approved (OS 13, decided by OS) |
| schematic | esquema; esquemático | provisional |
| not to scale | no está a escala | provisional |
| logarithmic scale | escala logarítmica | approved |

## 3. Units and unit words inside labels

Symbols are unchanged (K, bar, L, mol, J, kJ, eV, nm, pm, cm⁻¹, s, h, Pa, Hz, T). Words:

| English | Spanish | Status |
| --- | --- | --- |
| molecule⁻¹ (in units) | molécula⁻¹ | provisional (as German D12) |
| arbitrary units (a.u.) | unidades arbitrarias (u. a.) | provisional |
| kelvin, kelvins (spoken in long descriptions) | kelvin, kelvins | OPEN (memory) |
| joules, kilojoules per mole | joules, kilojoules por mol | approved (OS 9, decided by OS) |
| cubic centimeters per molecule per second | centímetros cúbicos por molécula y por segundo | provisional |
| reciprocal centimeters | centímetros recíprocos | OPEN (native) |
| percent | por ciento | provisional |
| degrees Celsius | grados Celsius | approved |
| per | por | approved |
| … divided by … | … dividido entre … (Am.) / dividido por … | provisional: "dividido por" chosen (understood everywhere) |

## 4. Substances that recur in labels

| English | Spanish | English | Spanish |
| --- | --- | --- | --- |
| nitrogen | nitrógeno | water | agua |
| argon | argón | oxygen | oxígeno |
| methane | metano | helium | helio |
| ethanol | etanol | ammonia | amoníaco |
| carbon dioxide | dióxido de carbono | carbon monoxide | monóxido de carbono |
| hydrogen | hidrógeno | nitric oxide (NO) | monóxido de nitrógeno (term base) |
| benzene | benceno | ozone | ozono |
| methanol | metanol | cyclohexane | ciclohexano |
| hydroxyl radical | radical hidroxilo | iodine | yodo |

Status: provisional (standard names, memory only), except dióxido/monóxido de carbono (phrases research, es.wikipedia).

## 5. Standard sentences of alt texts and long descriptions

The English long descriptions open with the axes and then walk through the marks. Spanish templates (provisional; one
native read-through):

| English pattern | Spanish pattern |
| --- | --- |
| Graph of X against Y (alt text opening) | Gráfica de X en función de Y |
| Two (three) graphs of … | Dos (tres) gráficas de … |
| Schematic of … | Esquema de … |
| Energy-level diagram of … | Diagrama de niveles de energía de … |
| Phase diagram of … | Diagrama de fases de … |
| Bar chart of … | Diagrama de barras de … |
| The horizontal axis is (shows) X, from #0 to #1 | El eje horizontal representa X, de #0 a #1 |
| The vertical axis is (shows) Y, from #0 to #1 | El eje vertical representa Y, de #0 a #1 |
| x axis; y axis | eje x; eje y (not "eje de abscisas/ordenadas" in alt texts: shorter and pan-Hispanic) |
| on a logarithmic scale | en escala logarítmica |
| A scale along the top gives T itself, from #0 to #1 kelvin | Una escala en el borde superior indica la propia T, de #0 a #1 kelvin |
| #0 kelvin divided by T | #0 kelvin dividido por T |
| the natural logarithm of k | el logaritmo natural de k |
| Both panels share the horizontal axis | Ambos paneles comparten el eje horizontal |
| Panel (a) plots (shows) … | El panel (a) representa (muestra) … |
| In panel (b), … | En el panel (b), … |
| On the left, … / On the right, … | A la izquierda, … / A la derecha, … |
| The solid curve is (shows) … | La curva continua representa … |
| The dashed (dotted, dash-dot) line marks … | La línea discontinua (punteada, de trazo y punto) marca … |
| A dotted horizontal (vertical) line marks … | Una línea punteada horizontal (vertical) marca … |
| A shaded band marks the range … | Una banda sombreada marca el intervalo … |
| Open circles mark the measured values | Los círculos vacíos marcan los valores medidos |
| Dots mark the … | Los puntos marcan … |
| rises from #0 to #1; falls from … to … | sube de #0 a #1; baja de … a … |
| levels off at … | se estabiliza en … |
| has a maximum (minimum) at … | tiene un máximo (mínimo) en … |
| crosses zero at … | pasa por cero en … |
| follows a straight line with slope #0 | sigue una recta de pendiente #0 |
| lies above (below) the line | queda por encima (por debajo) de la recta |
| the scatter of the points about the line is about #0 percent | la dispersión de los puntos alrededor de la recta es de aproximadamente #0 por ciento |
| each with a short vertical error bar | cada uno con una barra de error vertical corta |
| about #0 times as large as | aproximadamente #0 veces el valor de (estilo_es R19; never "veces más grande") |
| labeled … | rotulado … / marcado con … |

## 6. Interface words of the HTML edition (from `translations/de/strings_de.py`, HTML_UI)

| English | Spanish | Status |
| --- | --- | --- |
| Chapter n; Part I | Capítulo n; Parte I | approved (estilo §9) |
| see; see also (index) | véase; véase también | provisional |
| Why it matters. / Sections. / Before you start. | Por qué importa. / Secciones. / Conocimientos previos. | approved (OS 17, recommendation adopted, OS: 'I trust you', 2026-11-24) |
| Book contents; Contents | Contenido del libro; Contenido | OPEN (native; "Índice" is ambiguous by region) |
| Previous and next (top / bottom) | Anterior y siguiente (arriba / abajo) | provisional |
| Up: / Previous: / Next: | Arriba: / Anterior: / Siguiente: | provisional |
| Long description and data / Long description | Descripción detallada y datos / Descripción detallada | approved (OS 17, recommendation adopted, OS: 'I trust you', 2026-11-24) |
| Data plotted in the figure, file … | Datos representados en la figura, archivo … | provisional |
| download as CSV | descargar en CSV | provisional |
| Solution of P10.4 | Resolución de P10.4 | approved (OS 17, recommendation adopted, OS: 'I trust you', 2026-11-24) |
| Show answer / Show solution | Mostrar respuesta / Mostrar resolución | approved (OS 17, recommendation adopted, OS: 'I trust you', 2026-11-24) |
| Value / Source / Used in / Quantity (data cards) | Valor / Fuente / Se usa en / Magnitud | provisional |
| wide figure (scrolls sideways on a narrow screen) | figura ancha (se desplaza lateralmente en pantallas estrechas) | provisional |
| Try it | Pruébelo | approved (OS 17, recommendation adopted, OS: 'I trust you', 2026-11-24) |
| Temperature, K (slider) | Temperatura, K | approved |
| This interactive figure needs JavaScript; … | Esta figura interactiva necesita JavaScript; … | provisional |
| Table n, rows a to b | Tabla n, filas a a b | provisional (reads oddly: "filas de a a b" preferred) |
| Back matter | Material complementario | provisional |

## 7. Book structure words (cover, part pages, PDF title)

| English | Spanish | Status |
| --- | --- | --- |
| Thermodynamics | Termodinámica | approved |
| Kinetics | Cinética | approved (OS 29, recommendation adopted, OS: 'I trust you', 2026-11-24): "Cinética", not "Cinética química" |
| Quantum mechanics | Mecánica cuántica | approved |
| Spectroscopy | Espectroscopia | OPEN (native): RAE accepts espectroscopia and espectroscopía; es.wikipedia titles use both |
| Statistical mechanics | Mecánica estadística | approved (OS 29, recommendation adopted, OS: 'I trust you', 2026-11-24): the standard name with the English scope (es.wikipedia title, checked 2026-11-23; "Termodinámica estadística" has no article); "Termodinámica estadística", usual in chemistry courses (UNAM, Valencia), narrows the part to thermodynamics, while Chapter 27 applies it to rates |
| Foundations (Chapter 0) | Fundamentos | provisional |
| Title | Fisicoquímica: un libro de texto vivo y adaptable | approved (OS 5, decided by OS) (cover text to OS, as for German) |
| Solutions; Answers | Soluciones; Respuestas | approved (OS 17, recommendation adopted, OS: 'I trust you', 2026-11-24) |
| Cover; Cover verso | Cubierta; Reverso de la cubierta | provisional |

## 8. Word values

| English | Spanish |
| --- | --- |
| zero … twelve | cero, uno/una, dos, tres, cuatro, cinco, seis, siete, ocho, nueve, diez, once, doce |
| thirteen … twenty; thirty … hundred | trece, catorce, quince, dieciséis, diecisiete, dieciocho, diecinueve, veinte; treinta, cuarenta, cincuenta, cien (ciento before a number) |
| January … December | enero, febrero, marzo, abril, mayo, junio, julio, agosto, septiembre, octubre, noviembre, diciembre (lowercase) |
| yes / no | sí / no |
| twice, three times | el doble, el triple; dos veces, tres veces |

Status: provisional (standard; RAE also accepts "setiembre"; "septiembre" chosen).

## Counts

192 table rows in sections 1–8 (several rows hold a pair or a list of English strings): 58 approved through the term
base, 14 tied to an OS item, 7 waiting for the native reviewer, the rest provisional.
