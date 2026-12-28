# Makefile para la compilación de la colección de manuales SPL en Quarto
# Repositorio: VuelaLibre-net/teoria-licencia-SPL

# Directorios de salida
BUILD_DIR = build
PDF_OUT = $(BUILD_DIR)/pdf
EPUB_OUT = $(BUILD_DIR)/epub
RAG_OUT = $(BUILD_DIR)/rag
WEB_OUT = $(BUILD_DIR)/web
ANKI_OUT = $(BUILD_DIR)/anki
AUDIO_OUT = $(BUILD_DIR)/audio

# Lista de libros de la colección (01 al 09)
LIBROS = 01-derecho-aereo-atc \
         02-factores-humanos \
         03-meteorologia \
         04-comunicaciones \
         05-principios-vuelo \
         06-procedimientos-operativos \
         07-planificacion-rendimiento \
         08-aeronave-sistemas \
         09-navegacion

# Edición inglesa, en piloto. Vive en en/ y no dentro de cada libro: la fecha
# de un libro es la del último commit que tocó su carpeta, y un fichero inglés
# ahí dentro movería la fecha —y el nombre— de los entregables en español.
#
# No entra en `all` ni en los agregados rag/epub/web/anki: el CI y el release
# cuentan exactamente 9 entregables de cada tipo. Se compila con `make en`.
LIBROS_EN = en/01-air-law-atc \
            en/02-human-performance \
            en/03-meteorology \
            en/04-communications \
            en/05-principles-of-flight \
            en/06-operational-procedures \
            en/07-flight-performance-planning \
            en/08-aircraft-general-knowledge \
            en/09-navigation

.PHONY: all en help clean prune rag epub web anki anki-completo reconocimientos $(LIBROS) $(LIBROS_EN) completo completo-pdf completo-epub completo-rag

# Fuentes para los reconocimientos y estado de revisores
fuentes_revisores = recursos/estado-revisores.json tools/actualizar-reconocimientos.py

# Por defecto, compilar toda la colección de libros (01 a 09). El manual
# completo se añade al final del Makefile, cuando sus variables ya existen.
all: $(LIBROS)

# La edición inglesa (piloto).
en: $(LIBROS_EN)

# Los libros de la edición inglesa, uno por línea: el CI los lee de aquí en vez
# de repetir la lista.
.PHONY: libros-en
libros-en:
	@for libro in $(LIBROS_EN); do echo "$$libro"; done

# --- AUTO-CONSOLIDACIÓN Y VARIABLES DEL MANUAL COMPLETO ---
# La limpieza sólo necesita los nombres de build/; evita reescribir los preliminares.
ifneq ($(MAKECMDGOALS),prune)
_ := $(shell python3 tools/consolidar-completo.py)

version_completo = $(shell $(SED_VERSION) recursos-completo/_quarto-completo.yml | head -1)
endif
fecha_corta_completo = $(shell iso=$$(git log -1 --format=%cs 2>/dev/null); \
	[ -n "$$iso" ] || iso=$$(date +%F); echo "$${iso#??}" | tr -d -)
sufijo_completo = $(version_completo)-$(fecha_corta_completo)

pdf_completo = $(PDF_OUT)/manual-completo-$(sufijo_completo).pdf
epub_completo = $(EPUB_OUT)/manual-completo-$(sufijo_completo).epub
rag_completo = $(RAG_OUT)/manual-completo-$(sufijo_completo).md


# Los qmd propios del manual completo (fuente + los que genera consolidar) viven
# en recursos-completo/, salvo index.qmd, que Quarto exige en la raíz como home
# page del libro. Los capítulos de las 9 asignaturas se añaden aparte en
# fuentes_completo.
fuentes_completo_propias = index.qmd recursos-completo/licencia.qmd recursos-completo/dedicatoria.qmd recursos-completo/epigrafe.qmd recursos-completo/reconocimientos.qmd recursos-completo/introduccion.qmd recursos-completo/apendice-syllabus-completo.qmd recursos-completo/glosario.qmd recursos-completo/bibliografia.qmd recursos-completo/colofon.qmd recursos-completo/contracubierta.qmd

# Fuentes completas (los qmd propios del completo más los qmd e imágenes de las 9 asignaturas)
fuentes_completo = $(fuentes_completo_propias) $(fuentes_revisores) \
                   $(foreach libro,$(LIBROS),$(call fuentes_texto_de,$(libro)) $(call fuentes_imagen_de,$(libro)))

# Imágenes de cubierta del completo. Van aparte (como fuentes_imagen_de por
# libro): sólo las consumen PDF y EPUB, no el RAG. El template las declara en
# cubierta:/epub-cover-image: (frente.jpg, la portada) y contracubierta:
# (reverso.jpg); sin listarlas, cambiar la portada no rehace el entregable.
fuentes_cover_completo = recursos-completo/frente.jpg recursos-completo/reverso.jpg

# --- REGLAS GENERALES PARA CUALQUIER LIBRO ---
# Los .qmd de cada libro son la fuente canónica: se editan a mano y ninguna
# regla los genera. Make sólo compila los entregables a partir de ellos.

# Datos que el colofón no puede saber por sí mismo y se inyectan al compilar.
#
# La fecha sale del último commit que tocó el libro, no del mtime: en un clon
# recién hecho los ficheros llevan la fecha del clonado, no la de su edición.
# Si git no responde (tarball sin historia), se cae a hoy.
#
# El mes se traduce con una tabla y no con LC_TIME=es_ES: si el runner no tiene
# ese locale, `date` no falla, escribe el mes en inglés y nadie se entera.
#
# Todo en sh portable: make usa /bin/sh, donde no existen ni ${var:5:2} ni
# $((10#08)) (bashismos). `expr` interpreta los ceros a la izquierda en decimal,
# que es justo lo que hace falta para los meses 01-09.
MESES = enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre
MONTHS = January February March April May June July August September October November December

# Idioma de un libro: los de en/ son la edición inglesa; el resto, español.
idioma_de = $(if $(filter en/%,$(1)),en,es)

# La extracción de la versión y la fecha se escriben UNA vez y se usan de dos
# maneras: dentro de las recetas (donde make deja que las expanda el shell) y al
# parsear el Makefile (donde hacen falta ya resueltas, para construir el nombre
# del fichero). Compartir el patrón evita que las dos formas divierjan, que es
# el modo de fallo habitual aquí: divergen y todo sigue compilando.
SED_VERSION = sed -n 's/^version: *"\{0,1\}\([^"]*\)"\{0,1\}/\1/p'
GIT_FECHA_ISO = git log -1 --format=%cs --

fecha_libro = $$(iso=$$($(GIT_FECHA_ISO) $(1)/ 2>/dev/null); [ -n "$$iso" ] || iso=$$(date +%F); \
	y=$$(echo $$iso | cut -d- -f1); m=$$(echo $$iso | cut -d- -f2); d=$$(echo $$iso | cut -d- -f3); \
	$(if $(filter en,$(call idioma_de,$(1))),set -- $(MONTHS); shift $$(expr $$m - 1); \
	echo "$$(expr $$d + 0) $$1 $$y",set -- $(MESES); shift $$(expr $$m - 1); \
	echo "$$(expr $$d + 0) de $$1 de $$y"))
version_quarto = $$(quarto --version 2>/dev/null || echo "?")
version_libro = $$($(SED_VERSION) $(1)/_quarto.yml | head -1)

# --- NOMBRE DE LOS ENTREGABLES ---
# Los ficheros llevan versión y fecha: `09-navegacion-0.8.1-260716.pdf`. Los
# dos datos están dentro del libro (portadilla y colofón), pero un PDF
# descargado se identifica por su nombre sin llegar a abrirlo, y así dos
# versiones del mismo libro no se pisan en la carpeta de descargas.
#
# La fecha es la MISMA del colofón —el último commit que tocó el libro—, no la
# de compilación: si fuera la de compilación, el nombre cambiaría en cada build
# sin que el libro hubiera cambiado, y dejaría de identificar nada.
#
# Estas versiones se resuelven al parsear (`$(shell ...)`) porque forman parte
# del nombre del objetivo, y make necesita saberlo antes de decidir qué hacer.
version_de = $(shell $(SED_VERSION) $(1)/_quarto.yml | head -1)
fecha_corta_de = $(shell iso=$$($(GIT_FECHA_ISO) $(1)/ 2>/dev/null); \
	[ -n "$$iso" ] || iso=$$(date +%F); echo "$${iso#??}" | tr -d -)
fecha_iso_de = $(shell iso=$$($(GIT_FECHA_ISO) $(1)/ 2>/dev/null); \
	[ -n "$$iso" ] || iso=$$(date +%F); echo "$$iso")
sufijo_de = $(call version_de,$(1))-$(call fecha_corta_de,$(1))
# El nombre del entregable es el de la carpeta, sin la ruta: los libros ingleses
# viven en en/ y su slug inglés ya los distingue de los españoles.
pdf_de = $(PDF_OUT)/$(notdir $(1))-$(call sufijo_de,$(1)).pdf
epub_de = $(EPUB_OUT)/$(notdir $(1))-$(call sufijo_de,$(1)).epub
rag_de = $(RAG_OUT)/$(notdir $(1))-$(call sufijo_de,$(1)).md
web_de = $(WEB_OUT)/$(notdir $(1))-$(call sufijo_de,$(1)).web.tar.gz

# ⚠️ El mazo Anki NO usa `sufijo_de`, y no es un descuido. Sus tarjetas no viven
# en `<libro>/` sino en `tools/anki/mazos/<libro>/` (ver tools/anki/construir.py:
# guardarlas dentro movería la fecha del colofón de los otros cuatro entregables
# cada vez que se corrigiera una tarjeta). Con `fecha_corta_de` —el último commit
# que tocó el libro— corregir una tarjeta no cambiaría el nombre del .apkg, y
# caeríamos en la trampa de siempre: make lo da por al día, sale con 0 y no hay
# fichero nuevo que delate que no se ha compilado nada.
#
# `git log` con dos rutas devuelve el commit más reciente que tocó CUALQUIERA de
# las dos, que es justo lo que hace falta.
fecha_corta_anki_de = $(shell iso=$$($(GIT_FECHA_ISO) $(1)/ tools/anki/mazos/$(1)/ 2>/dev/null); \
	[ -n "$$iso" ] || iso=$$(date +%F); echo "$${iso#??}" | tr -d -)
fecha_iso_anki_de = $(shell iso=$$($(GIT_FECHA_ISO) $(1)/ tools/anki/mazos/$(1)/ 2>/dev/null); \
	[ -n "$$iso" ] || iso=$$(date +%F); echo "$$iso")
anki_de = $(ANKI_OUT)/$(notdir $(1))-$(call version_de,$(1))-$(call fecha_corta_anki_de,$(1)).apkg

# Sólo se retiran versiones anteriores cuando la receta termina con éxito.
# Cada receta limita la limpieza a su propio entregable, también con make -j.
prune_cmd = python3 tools/prune.py "$(BUILD_DIR)" $(notdir $(LIBROS) $(LIBROS_EN))
prune_generado = $(prune_cmd) --generado "$@"

prune:
	@$(prune_cmd) $(if $(filter 1,$(DRY_RUN)),--simular)

# El número de tema sale del prefijo del directorio (04-comunicaciones -> 4).
numero_de = $(shell echo $(notdir $(1)) | cut -d- -f1 | sed 's/^0//')

# --- ENTRADAS DE CADA LIBRO ---
# De qué depende un entregable. Se escriben aquí, una vez, para que las tres
# reglas no diverjan sin avisar.
#
# El texto: los .qmd y el _quarto.yml, que decide qué ficheros entran y en qué
# orden (y de él salen título, versión y repo-url).
fuentes_texto_de = $(wildcard $(1)/*.qmd) $(1)/_quarto.yml

# Las imágenes. Van aparte porque sólo las consumen PDF y EPUB: `imagenes/` la
# referencian los capítulos, y `cover/` la portada, la contracubierta y la
# cubierta del EPUB (cubierta:/contracubierta:/epub-cover-image: del
# _quarto.yml). El entregable para RAG no las mira —se queda con el pie, que
# vive en el .qmd—, así que no las lista: rehacerlo al retocar un JPEG sería
# trabajo para nada.
fuentes_imagen_de = $(wildcard $(1)/imagenes/*) $(wildcard $(1)/cover/*)

# La extensión de maquetado. No depende del libro, pero es entrada igual que los
# .qmd: tocar preliminares.typ cambia el PDF de los nueve.
#
# Se parte en dos porque cada formato consume una cosa distinta, y así no se
# rehace un entregable que no ha cambiado. Lo que el PDF necesita: los .typ
# (include-in-header y template-partials), los filtros .lua y el _extension.yml,
# que declara cuáles de ellos entran.
fuentes_typst = $(wildcard _extensions/orange-book-es/*.typ) \
                $(wildcard _extensions/orange-book-es/*.lua) \
                _extensions/orange-book-es/_extension.yml

# El EPUB no ejecuta nada de la extensión typst —ni el filtro, ni las funciones—:
# sólo se lleva esta hoja, que cada _quarto.yml enlaza con include-in-header.
fuentes_epub = _extensions/orange-book-es/epub-estilos.html \
                tools/epub/optimizar_imagenes.py tools/epub/renumerar_completo.py \
                tools/epub/validar.py

# El HTML web se genera directamente con Quarto: necesita todas las fuentes e
# imágenes como PDF/EPUB, pero no ejecuta los filtros exclusivos de Typst.
fuentes_web = tools/web/construir.py tools/web/imagenes.py

# El mazo Anki no lee los .qmd: sus tarjetas son fuente canónica aparte, escritas
# a mano en tools/anki/mazos/<libro>/. Del libro sólo necesita el _quarto.yml
# (título y versión), que ya entra por `fuentes_texto_de`. Los .qmd entran igual
# —a través de esa misma variable— porque una corrección del manual puede
# invalidar una tarjeta, y más vale recompilar de más que publicar un mazo que
# contradice al libro.
fuentes_anki = tools/anki/construir.py tools/anki/modelo.py
mazos_de = $(wildcard tools/anki/mazos/$(1)/*.yml)

# ⚠️ El paquete typst vendorizado (typst/packages/…/lib.typ) NO se lista, y no es
# un olvido. Quarto lo copia a la caché de cada libro y NO la refresca cuando
# cambia: la clave es el nombre y la versión, que no se tocan. Listarlo aquí
# prometería una reconstrucción que sí ocurriría... pero compilando otra vez con
# la copia vieja, con lo que el fallo pasaría de «no recompila» a «recompila y
# sigue igual», que es peor de diagnosticar. Ése necesita `make clean`, como
# avisa el CLAUDE.md.

# Estado editorial del libro, deducido de su versión. Se calcula AQUÍ y no en
# Typst porque el Makefile es el único punto por el que pasan los dos formatos:
# el EPUB no ejecuta nada de la extensión typst y se quedaba sin enterarse del
# estado. Una sola fuente para PDF y EPUB.
#
# Estado editorial del libro, deducido de su versión.
#
#   >= 1.0.0 (final) completado (cadena vacía: apaga la marca y la nota)
#   1.x-rc.n        candidato de versión (un candidato es ANTERIOR a la 1.x.0)
#   0.9.x           en revisión
#   0.8.x           creando ilustraciones
#   0.7.x y menos   en desarrollo
estado_libro = $$(v=$$($(SED_VERSION) $(1)/_quarto.yml 2>/dev/null || $(SED_VERSION) $(1)/_quarto-completo.yml 2>/dev/null | head -1); \
	case "$$v" in *-*) pre=1 ;; *) pre=0 ;; esac; \
	base=$${v%%-*}; may=$$(echo "$$base" | cut -d. -f1); men=$$(echo "$$base" | cut -d. -f2); \
	case "$$may$$men" in *[!0-9]*|"") echo ""; exit ;; esac; \
	case "$$v" in *-rc*) echo "Candidato de versión"; exit ;; esac; \
	if [ "$$may" -ge 1 ] && [ "$$pre" -eq 0 ]; then echo ""; \
	elif [ "$$may" -ge 1 ] || [ "$$men" -ge 9 ]; then echo "En revisión"; \
	elif [ "$$men" -ge 8 ]; then echo "Creando ilustraciones"; \
	else echo "En desarrollo"; fi)

# ⚠️ Sin dos puntos en las notas: Quarto lee el valor de --metadata como YAML y
# «a: b» dejaría de ser un texto.
nota_libro = $(call nota_libro_$(call idioma_de,$(1)),$(1))
nota_libro_es = $$(case "$(call estado_libro,$(1))" in \
	"Candidato de versión") echo "Revisión técnica completada, pendiente de la validación final de los instructores. Puede recibir correcciones puntuales antes de la edición definitiva." ;; \
	"En revisión") echo "Edición pendiente de revisión técnica por más instructores. El contenido puede cambiar antes de la versión definitiva." ;; \
	"Creando ilustraciones") echo "El texto está completo pero NO HA SIDO REVISADO y las ilustraciones aún se están elaborando." ;; \
	"En desarrollo") echo "Texto e ilustraciones en elaboración. Contenido provisional, sujeto a cambios." ;; \
	*) echo "" ;; esac)
nota_libro_en = $$(case "$(call estado_libro,$(1))" in \
	"Candidato de versión") echo "Technical review by the instructors is complete. Minor corrections may still be made before the final edition." ;; \
	"En revisión") echo "This edition is awaiting technical review by more instructors. The content may change before the final version." ;; \
	"Creando ilustraciones") echo "The text is complete but HAS NOT BEEN REVIEWED, and the illustrations are still in progress." ;; \
	"En desarrollo") echo "Text and illustrations in progress. Provisional content, subject to change." ;; \
	*) echo "" ;; esac)

# La etiqueta que se IMPRIME (marca de agua, portadilla, aviso del EPUB,
# cabecera del RAG, manifiesto web, tarjeta de aviso Anki). `estado_libro` sigue
# devolviendo la etiqueta española en los dos idiomas porque es un dato —lo leen
# `make estados`, el guardián del README y las notas del release—; aquí sólo se
# traduce para mostrarlo.
#
# ⚠️ Se elige con el nombre de la variable y no con `$(if …)`: make cuenta los
# paréntesis dentro de un `$(if)` y el `)` de los patrones de `case` lo cierra
# antes de tiempo. El shell recibía la receta mutilada.
estado_visible = $(call estado_visible_$(call idioma_de,$(1)),$(1))
estado_visible_es = $(call estado_libro,$(1))
estado_visible_en = $$(case "$(call estado_libro,$(1))" in \
	"Candidato de versión") echo "Release candidate" ;; \
	"En revisión") echo "In review" ;; \
	"Creando ilustraciones") echo "Creating illustrations" ;; \
	"En desarrollo") echo "In development" ;; \
	*) echo "" ;; esac)

# Autoría y licencia en los metadatos del fichero: en el EPUB, `dc:rights`. Va aquí
# y no en cada _quarto.yml porque un commit dentro del libro movería su fecha.
derechos = © 2026 VuelaLibre.net. CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)

# Las reglas se generan una por libro, y no como regla de patrón, porque el
# nombre del entregable ya no se deduce del nombre del libro: lleva la versión y
# la fecha, que hay que resolver leyendo el _quarto.yml y git.
#
# ⚠️ Dependen de TODAS las entradas: los .qmd del libro, sus imágenes Y la
# extensión de maquetado. Cada vez que ha faltado una, `make` ha dado el
# entregable por al día y ha salido con 0 sin recompilar:
#
#   * con index.qmd solo, editar un capítulo no rehacía nada. Pasó: un pie de
#     figura corregido siguió saliendo roto en el PDF ya generado;
#   * sin la extensión, editar preliminares.typ tampoco. Pasó al rediseñar la
#     página de créditos: se tocaba el Typst, se compilaba, y salía igual.
#
# No salta a la vista porque el nombre lleva la fecha del último commit del
# libro, y al confirmar suele aparecer un nombre nuevo que sí se construye...
# salvo que ese día ya hubiera un commit, que es justo cuando estás iterando. En
# el CI no se ve nunca, porque clona limpio.
#
# Cualquier opción que se pase a `quarto render` hay que ponerla en las DOS
# recetas, la del PDF y la del EPUB. Nueve EPUB se publicaron con los shortcodes
# del colofón sin resolver por añadir --metadata sólo a una.
define reglas_de_libro
$(call pdf_de,$(1)): $(call fuentes_texto_de,$(1)) $(call fuentes_imagen_de,$(1)) $(fuentes_typst) $(fuentes_revisores)
	@mkdir -p $(PDF_OUT)
	@echo "==> [Quarto] Renderizando PDF (Typst) para $(1)..."
	quarto render $(1)/ --to orange-book-es-typst \
	  --metadata fecha-actualizacion="$$(call fecha_libro,$(1))" \
	  --metadata version-quarto="$$(call version_quarto)" \
	  --metadata estado="$$(call estado_visible,$(1))" \
	  --metadata rights="$$(derechos)" \
	  --metadata estado-nota="$$(call nota_libro,$(1))"
	@mv $(1)/_book/*.pdf $$@
	@$$(prune_generado)
	@echo "✓ PDF generado en $$@"

$(call epub_de,$(1)): $(call fuentes_texto_de,$(1)) $(call fuentes_imagen_de,$(1)) $(fuentes_epub) $(fuentes_revisores)
	@mkdir -p $(EPUB_OUT)
	@echo "==> [Quarto] Renderizando EPUB para $(1)..."
	quarto render $(1)/ --to epub \
	  --metadata fecha-actualizacion="$$(call fecha_libro,$(1))" \
	  --metadata version-quarto="$$(call version_quarto)" \
	  --metadata estado="$$(call estado_visible,$(1))" \
	  --metadata rights="$$(derechos)" \
	  --metadata estado-nota="$$(call nota_libro,$(1))"
	@mv $(1)/_book/*.epub $$@
	@python3 tools/epub/optimizar_imagenes.py $$@
	@$$(prune_generado)
	@echo "✓ EPUB generado en $$@"

# El entregable para RAG no pasa por Quarto: no soporta formatos de texto en
# proyectos de libro (avisa, no escribe nada y sale con 0). Lo arma pandoc con
# un filtro propio; ver tools/rag/construir.sh.
#
# Depende del texto y de la herramienta, pero NO de las imágenes: no viajan al
# RAG. Ver `fuentes_imagen_de`.
$(call rag_de,$(1)): $(call fuentes_texto_de,$(1)) tools/rag/construir.sh tools/rag/rag.lua $(fuentes_revisores)
	@echo "==> [pandoc] Generando Markdown para RAG de $(1)..."
	@tools/rag/construir.sh $(1) \
	  "$$(call version_libro,$(1))" \
	  "$$(call fecha_libro,$(1))" \
	  "$$(call estado_visible,$(1))" \
	  "$(call numero_de,$(1))" \
	  $$@
	@$$(prune_generado)
	@echo "✓ Markdown para RAG generado en $$@"

$(call web_de,$(1)): $(call fuentes_texto_de,$(1)) $(call fuentes_imagen_de,$(1)) $(fuentes_web) $(fuentes_revisores)
	@mkdir -p $(WEB_OUT)
	@echo "==> [Quarto] Renderizando paquete web para $(1)..."
	@tools/web/construir.py $(1) \
	  "$$(call version_libro,$(1))" \
	  "$(call fecha_iso_de,$(1))" \
	  "$$(call estado_visible,$(1))" \
	  "$$(call nota_libro,$(1))" \
	  $$@
	@$$(prune_generado)
	@echo "✓ Paquete web generado en $$@"

# El mazo Anki. Como el RAG, no pasa por Quarto: las tarjetas son fuente
# canónica propia y genanki arma el .apkg. Tampoco depende de las imágenes: a
# una tarjeta no le llega ninguna.
$(call anki_de,$(1)): $(call fuentes_texto_de,$(1)) $(call mazos_de,$(1)) $(fuentes_anki)
	@echo "==> [genanki] Generando mazo Anki de $(1)..."
	@tools/anki/construir.py $(1) \
	  "$$(call version_libro,$(1))" \
	  "$(call fecha_iso_anki_de,$(1))" \
	  "$$(call estado_visible,$(1))" \
	  $$@
	@$$(prune_generado)

.PHONY: $(1)
$(1): $(call pdf_de,$(1)) $(call epub_de,$(1)) $(call rag_de,$(1)) $(call web_de,$(1)) $(call anki_de,$(1))
endef

$(foreach libro,$(LIBROS) $(LIBROS_EN),$(eval $(call reglas_de_libro,$(libro))))

reconocimientos: $(fuentes_revisores)
	python3 tools/actualizar-reconocimientos.py

# Sólo los Markdown para RAG de los 9, sin recompilar PDF ni EPUB: es lo que se
# recarga en el cuaderno de NotebookLM, y cuesta segundos en vez de minutos.
rag: $(foreach libro,$(LIBROS),$(call rag_de,$(libro)))

# Sólo los EPUB de los 9, sin recompilar PDF, Markdown ni HTML web.
epub: $(foreach libro,$(LIBROS),$(call epub_de,$(libro)))

# Sólo los paquetes HTML para el sitio web.
web: $(foreach libro,$(LIBROS),$(call web_de,$(libro)))

# Sólo los mazos Anki de los 9. Es lo que se reimporta tras corregir tarjetas, y
# cuesta segundos: no pasa por Quarto.
anki: $(foreach libro,$(LIBROS),$(call anki_de,$(libro)))
	@python3 tools/anki/validar.py

# Los 9 mazos en un solo .apkg con el árbol entero, para compartirlo en AnkiWeb
# (ver tools/anki/ANKIWEB.md). No entra en `all` ni en `anki`: el CI y el release
# cuentan exactamente 9 mazos. La fecha es la del último commit que tocó
# cualquiera de los libros o de sus mazos, como en los sueltos.
fuentes_anki_completo = $(foreach libro,$(LIBROS),$(libro)/ tools/anki/mazos/$(libro)/)
fecha_corta_anki_completo = $(shell iso=$$($(GIT_FECHA_ISO) $(fuentes_anki_completo) 2>/dev/null); \
	[ -n "$$iso" ] || iso=$$(date +%F); echo "$${iso#??}" | tr -d -)
anki_completo = $(ANKI_OUT)/manual-completo-$(version_completo)-$(fecha_corta_anki_completo).apkg

anki-completo: $(anki_completo)
	@python3 tools/anki/validar.py $<

$(anki_completo): $(foreach libro,$(LIBROS),$(call fuentes_texto_de,$(libro)) $(call mazos_de,$(libro))) $(fuentes_anki) recursos-completo/_quarto-completo.yml
	@echo "==> [genanki] Generando mazo Anki de la colección completa..."
	@tools/anki/construir.py --completo $@ $(foreach libro,$(LIBROS),$(libro) \
	  "$(call version_libro,$(libro))" \
	  "$(call fecha_iso_anki_de,$(libro))" \
	  "$(call estado_visible,$(libro))")
	@$(prune_generado)

# --- REGLAS PARA EL MANUAL COMPLETO (9 PARTES) ---
completo: completo-pdf completo-epub completo-rag

completo-pdf: $(pdf_completo)
completo-epub: $(epub_completo)
completo-rag: $(rag_completo)

$(pdf_completo): $(fuentes_completo) $(fuentes_cover_completo) $(fuentes_typst) recursos-completo/_quarto-completo.yml
	@mkdir -p $(PDF_OUT)
	@echo "==> [Quarto] Renderizando PDF (Typst) para Manual Completo..."
	@cp recursos-completo/_quarto-completo.yml _quarto.yml
	quarto render . --to orange-book-es-typst \
	  --metadata fecha-actualizacion="$$(iso=$$(git log -1 --format=%cs -- . 2>/dev/null || date +%F); \
	    y=$$(echo $$iso | cut -d- -f1); m=$$(echo $$iso | cut -d- -f2); d=$$(echo $$iso | cut -d- -f3); \
	    set -- $(MESES); shift $$(expr $$m - 1); \
	    echo "$$(expr $$d + 0) de $$1 de $$y")" \
	  --metadata version-quarto="$(call version_quarto)" \
	  --metadata estado="$(call estado_libro,recursos-completo)" \
	  --metadata rights="$(derechos)" \
	  --metadata estado-nota="$(call nota_libro,recursos-completo)"
	@rm -f _quarto.yml
	@mv _book/*.pdf $@
	@$(prune_generado)
	@echo "✓ PDF del Manual Completo generado en $@"

$(epub_completo): $(fuentes_completo) $(fuentes_cover_completo) $(fuentes_epub) recursos-completo/_quarto-completo.yml
	@mkdir -p $(EPUB_OUT)
	@echo "==> [Quarto] Renderizando EPUB para Manual Completo..."
	@cp recursos-completo/_quarto-completo.yml _quarto.yml
	quarto render . --to epub \
	  --metadata fecha-actualizacion="$$(iso=$$(git log -1 --format=%cs -- . 2>/dev/null || date +%F); \
	    y=$$(echo $$iso | cut -d- -f1); m=$$(echo $$iso | cut -d- -f2); d=$$(echo $$iso | cut -d- -f3); \
	    set -- $(MESES); shift $$(expr $$m - 1); \
	    echo "$$(expr $$d + 0) de $$1 de $$y")" \
	  --metadata version-quarto="$(call version_quarto)" \
	  --metadata estado="$(call estado_libro,recursos-completo)" \
	  --metadata rights="$(derechos)" \
	  --metadata estado-nota="$(call nota_libro,recursos-completo)"
	@rm -f _quarto.yml
	@mv _book/*.epub $@
	@python3 tools/epub/optimizar_imagenes.py $@
	@python3 tools/epub/renumerar_completo.py $@
	@$(prune_generado)
	@echo "✓ EPUB del Manual Completo generado en $@"

$(rag_completo): $(fuentes_completo) tools/rag/construir.sh tools/rag/rag.lua recursos-completo/_quarto-completo.yml
	@echo "==> [pandoc] Generando Markdown para RAG de Manual Completo..."
	@tools/rag/construir.sh . \
	  "$(call version_completo)" \
	  "$$(iso=$$(git log -1 --format=%cs -- . 2>/dev/null || date +%F); \
	    y=$$(echo $$iso | cut -d- -f1); m=$$(echo $$iso | cut -d- -f2); d=$$(echo $$iso | cut -d- -f3); \
	    set -- $(MESES); shift $$(expr $$m - 1); \
	    echo "$$(expr $$d + 0) de $$1 de $$y")" \
	  "$(call estado_libro,recursos-completo)" \
	  "completo" \
	  $@
	@$(prune_generado)
	@echo "✓ Markdown para RAG de Manual Completo generado en $@"

# --- AUDIOLIBRO ---
# El audiolibro en español, generado con el VoiceStudio local (API REST en
# 127.0.0.1:3900; ver tools/audio/LEEME.md). No entra en `all`, ni en el CI, ni
# en el release: sintetizar un libro lleva horas de GPU y sólo se hace aquí.
#
#   make audio 01 cap01      el MP3 de un capítulo (también: 1, intro)
#   make audio 01            todos los MP3 del libro y su M4B
#   make audio-guion 01 cap01  sólo el guion, para revisarlo sin sintetizar
#   make audio-verificar 01 cap01  QA: transcripción, sonoridad y silencios
#                                  (SIN_ASR=1: sólo sonoridad y silencios)
#   make audio-voces [CREAR=1]   comprueba (o diseña) las voces del reparto
#
# Las palabras que siguen a `audio*` son argumentos, no objetivos: se les da
# una regla vacía para que make no intente construirlas. También vale la forma
# con variables, `make audio LIBRO=01 CAP=cap01`.
ifneq ($(filter audio audio-guion audio-verificar,$(firstword $(MAKECMDGOALS))),)
  AUDIO_ARGS := $(wordlist 2,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS))
  ifneq ($(AUDIO_ARGS),)
    $(eval $(AUDIO_ARGS):;@:)
  endif
endif
LIBRO ?= $(word 1,$(AUDIO_ARGS))
CAP ?= $(wordlist 2,99,$(AUDIO_ARGS))
libro_audio = $(filter $(LIBRO)-%,$(LIBROS))

# Versión, fecha, estado y sufijo salen de las mismas funciones que los demás
# entregables: el nombre del audio identifica la misma edición que el PDF.
audio_datos = --version "$(call version_libro,$(libro_audio))" \
	  --fecha "$(call fecha_libro,$(libro_audio))" \
	  --estado "$(call estado_visible,$(libro_audio))" \
	  --sufijo "$(call sufijo_de,$(libro_audio))" \
	  --salida $(AUDIO_OUT)

.PHONY: audio audio-guion audio-verificar audio-voces audio-libro-ok
audio-libro-ok:
	@[ -n "$(libro_audio)" ] || { echo "Uso: make audio NN [capNN …]   (NN = 01…09; p. ej. make audio 01 cap01)"; exit 2; }

audio: audio-libro-ok
	@tools/audio/audio.py $(libro_audio) $(CAP) $(audio_datos)

audio-guion: audio-libro-ok
	@tools/audio/audio.py $(libro_audio) $(CAP) --solo-guion $(audio_datos)

audio-verificar: audio-libro-ok
	@tools/audio/verificar.py $(AUDIO_OUT)/$(libro_audio)-$(call sufijo_de,$(libro_audio)) \
	  $(AUDIO_OUT)/guion/$(libro_audio) $(CAP) $(if $(SIN_ASR),--sin-asr)

audio-voces:
	@tools/audio/voces.py $(if $(CREAR),--crear)

# --- ESPEJO INDEXABLE DEL CONTENIDO ---
# Copia los .qmd de los 9 libros con extensión .md para que un indexador de
# código pueda leerlos. No es un entregable: no se publica, no lleva versión ni
# fecha y no entra en `all`.
#
# Existe porque el indexador (codebase-memory-mcp) no conoce la extensión .qmd
# —es un binario compilado, sin variable de entorno para añadir extensiones— y
# los 9 libros se quedaban fuera del grafo: quedaba indexada la cadena de
# producción y no la materia.
#
# ⚠️ Tienen que ser COPIAS. Un symlink .md -> .qmd crea el nodo del fichero pero
# el indexador no lee su contenido: 0 secciones, y el proyecto sale indexado y
# vacío sin dar error. Comprobado.
#
# El espejo vive FUERA del árbol de trabajo a propósito: son 177 duplicados de
# la fuente canónica y dentro del repositorio se editarían por error. Cambiar el
# destino: `make espejo ESPEJO=/otro/sitio`.
#
# No se sincroniza solo: tras editar un .qmd hay que volver a lanzarlo y
# reindexar, o las consultas devuelven la versión vieja sin avisar.
ESPEJO ?= ../aesa-spl-quatro-contenido

.PHONY: espejo
espejo:
	@if [ -e "$(ESPEJO)" ] && [ ! -f "$(ESPEJO)/LEEME.md" ]; then \
		echo "✗ $(ESPEJO) existe y no parece un espejo (no tiene LEEME.md): no se toca."; \
		exit 1; \
	fi
	@rm -rf "$(ESPEJO)"
	@mkdir -p "$(ESPEJO)"
	@for libro in $(LIBROS); do \
		mkdir -p "$(ESPEJO)/$$libro"; \
		for qmd in $$libro/*.qmd; do \
			cp "$$qmd" "$(ESPEJO)/$${qmd%.qmd}.md"; \
		done; \
		cp $$libro/CHANGELOG-*.md "$(ESPEJO)/$$libro/"; \
	done
	@printf '%s\n' \
		'# Espejo de contenido — NO EDITAR' '' \
		'Copias de los `.qmd` de aesa-spl-quatro, renombradas a `.md` para que las' \
		'lea un indexador de código. La fuente canónica es `<libro>/*.qmd` en el' \
		'repositorio; lo que se edite aquí no se publica y se pierde al regenerar.' '' \
		'Regenerar: `make espejo` en el repositorio.' > "$(ESPEJO)/LEEME.md"
	@echo "✓ Espejo de $$(ls $(ESPEJO)/*/*.md | grep -vc CHANGELOG) ficheros" \
	      "($$(ls $(ESPEJO)/*/*.md | grep -c '/cap[0-9]') capítulos) en $(ESPEJO): reindexa para verlo"

# --- UTILIDADES ---

# Muestra los targets principales y los libros compilables.
help:
	@printf '%s\n' 'Targets disponibles:' ''
	@printf '  make %-35s %s\n' 'all' 'Compila los 9 libros (PDF + EPUB + RAG + web).'
	@printf '  make %-35s %s\n' 'completo' 'Compila el libro unificado completo (PDF + EPUB + RAG).'
	@printf '  make %-35s %s\n' 'rag' 'Sólo los Markdown para RAG de los 9 libros.'
	@printf '  make %-35s %s\n' 'epub' 'Sólo los 9 EPUB optimizados.'
	@printf '  make %-35s %s\n' 'web' 'Sólo los paquetes HTML para el sitio web.'
	@printf '  make %-35s %s\n' 'anki' 'Sólo los 9 mazos Anki (.apkg), y los valida.'
	@printf '  make %-35s %s\n' 'anki-completo' 'Los 9 mazos en un solo .apkg, para AnkiWeb.'
	@printf '  make %-35s %s\n' 'estados' 'Muestra libro, versión y estado editorial.'
	@printf '  make %-35s %s\n' 'espejo' 'Copia los .qmd como .md fuera del repo, para indexar.'
	@printf '  make %-35s %s\n' 'prune [DRY_RUN=1]' 'Borra versiones antiguas de cada entregable. DRY_RUN=1 solo las lista.'
	@printf '  make %-35s %s\n' 'clean' 'Borra build/, _book/, cachés y archivos unificados en raíz.'
	@printf '  make %-35s %s\n' 'en' 'Compila la edición inglesa (piloto).'
	@printf '  make %-35s %s\n' 'audio NN [capNN ...]' 'Audiolibro: MP3 del capítulo, o MP3 y M4B del libro.'
	@printf '  make %-35s %s\n' 'audio-guion NN [capNN ...]' 'Sólo el guion del audiolibro, sin sintetizar.'
	@printf '  make %-35s %s\n' 'audio-verificar NN [capNN ...]' 'QA del audio: transcripción, sonoridad, silencios.'
	@printf '  make %-35s %s\n' 'audio-voces [CREAR=1]' 'Comprueba (o crea) las voces del reparto.'
	@printf '%s\n' '' 'Libros:'
	@for libro in $(LIBROS) $(LIBROS_EN); do \
		printf '  make %-35s %s\n' "$$libro" 'Compila ese libro (PDF + EPUB + RAG + web).'; \
	done

# Imprime "libro|versión|estado" para los 9 libros, una línea por libro.
#
# Existe para que el guardián del README (y quien quiera consultarlo a mano) lea
# el estado de la MISMA fuente que lo inyecta en los entregables, en vez de
# reimplementar la deducción de `estado_libro` en otro sitio. Dos copias de esta
# regla acabarían divergiendo, y aquí las divergencias no dan error: compilan.
#
# Los libros completados salen con el estado literal "Completado"; internamente
# `estado_libro` devuelve la cadena vacía, que es lo que apaga la marca de agua
# y la nota, pero como texto no serviría.
.PHONY: estados
estados:
	@for libro in $(LIBROS); do \
		v="$(call version_libro,$$libro)"; \
		e="$(call estado_libro,$$libro)"; \
		echo "$$libro|$$v|$${e:-Completado}"; \
	done

# Limpieza de los entregables y las cachés de Quarto.
# NO toca los .qmd, _quarto.yml ni imagenes/: son la fuente canónica de la
# colección, viven en git y no se regeneran a partir de nada.
clean:
	rm -rf $(BUILD_DIR) _book .quarto
	@for libro in $(LIBROS) $(LIBROS_EN); do \
		rm -rf $$libro/_book $$libro/.quarto; \
	done
	rm -f recursos-completo/_quarto-completo.yml recursos-completo/glosario.qmd recursos-completo/apendice-syllabus-completo.qmd recursos-completo/licencia.qmd recursos-completo/dedicatoria.qmd recursos-completo/reconocimientos.qmd recursos-completo/bibliografia.qmd _quarto.yml

# El manual completo se añade a `all` al final, cuando SED_VERSION y el resto de
# variables de las que dependen sus nombres ya están definidas.
all: $(pdf_completo) $(epub_completo) $(rag_completo)
