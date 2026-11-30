# Gestor d'incidencies

Projecte base del modul `0488 - Desenvolupament d'interficies`.

Aquest projecte defineix una aplicacio d'escriptori en Python amb PySide6 per gestionar incidencies: alta, edicio, cerca, filtres, canvi d'estat i persistencia local en JSON. La intencio docent es tenir una base comuna, completa i ampliable per tots els RA del curs.

## Funcionalitats

- Llistat d'incidencies en taula.
- Alta i edicio amb validacio basica.
- Cerca per text, estat i prioritat.
- Canvi rapid d'estat a `tancada`.
- Eliminacio amb confirmacio.
- Panell de detall de la incidencia seleccionada.
- Component visual reutilitzable `BadgeEstatIncidencia` per mostrar estats d'incidencia.
- Persistencia local en `gestor_incidencies/data/incidents.json`.
- Dades inicials en `gestor_incidencies/resources/incidents_seed.json`.
- Proves unitarias de domini, repositori i servei sense dependencia de GUI.
- Proves GUI del component visual amb `pytest-qt`.

## Disseny de la finestra principal (MainWindow)

Per fer la finestra principal ens hem basat en el prototip que vam preparar a Figma. Hem fet el disseny amb Qt Designer i l'hem guardat al fitxer `ui/main_window.ui`. Des del fitxer `ui/main_window.py` carreguem la interfície amb `QUiLoader` i connectem els botons amb les funcions corresponents. D'aquesta manera podem modificar el disseny sense haver de tornar a fer tota la part de programació.

Hem dividit la finestra en dues parts. A l'esquerra tenim una taula amb l'identificador, el nom, l'estat, la prioritat i la data de cada incidència. A la dreta mostrem tota la informació de la incidència seleccionada. Hem decidit fer-ho així perquè ens semblava més còmode poder consultar diverses incidències sense haver d'obrir i tancar una finestra cada vegada.

A la part superior hem deixat només tres botons: Incidències, Crear nova incidència i Filtrar. Els botons d'editar, finalitzar i eliminar els hem posat al panell de detall, ja que són accions que afecten la incidència que tenim seleccionada. També podem editar una incidència fent doble clic sobre la taula o accedir a les diferents accions amb el botó dret del ratolí.

Pel que fa als colors, hem mantingut els tons blaus i els fons clars del prototip inicial. No volíem carregar massa la pantalla, ja que la part més important és la informació de les incidències.

Quan premem el botó de crear una nova incidència, s'obre una finestra emergent amb el formulari. Hem mantingut el mateix estil que a la pantalla principal perquè les dues finestres siguin coherents. Abans de desar es comprova que els camps obligatoris estiguin omplerts. També es demana confirmació abans d'eliminar una incidència o sortir del formulari si hi ha canvis sense desar, per evitar perdre informació per error.

La finestra principal utilitza el servei d'incidències que ja tenim al projecte. Quan creem, editem o eliminem una incidència, s'actualitzen les dades i es torna a carregar la taula. Els filtres permeten reduir el llistat segons el text, l'estat, la prioritat o la categoria, i podem tornar a veure totes les incidències netejant els filtres. Les dades es continuen guardant al fitxer JSON, de manera que no hem necessitat afegir una base de dades per fer aquest canvi d'interfície.

En general, hem intentat que sigui una aplicació senzilla d'utilitzar, amb les opcions més habituals a mà i sense afegir pantalles que no siguin necessàries.

## Disseny de la finestra de creació d'incidències

Per fer aquesta part hem treballat amb Qt Designer i hem seguit el mateix estil que a la finestra principal. Hem mantingut el títol Gestor de incidencias i els tres botons de la part superior, amb tons blaus, text blanc i vores arrodonides. Així no sembla que estiguem en una aplicació diferent quan canviem de pantalla.

### Camps del formulari

Hem organitzat el formulari amb els camps següents:

- **Nom:** `QLineEdit` per escriure el nom de la incidència.
- **Motiu:** `QTextEdit` per explicar el problema amb més detall.
- **Estat:** `QComboBox` amb les opcions `oberta`, `en_proces`, `bloquejada` i `tancada`.
- **Prioritat:** `QComboBox` amb les opcions `baixa`, `mitjana`, `alta` i `critica`.
- **Data:** `QDateEdit` per seleccionar la data des d'un calendari.
- **Categoria:** `QLineEdit` per indicar la categoria.
- **Responsable:** `QLineEdit` per indicar qui s'encarrega de la incidència.

Hem donat més espai al camp del motiu perquè normalment necessitarem escriure més d'una línia. Per a l'estat i la prioritat hem preferit utilitzar desplegables en comptes de camps de text, ja que les opcions són fixes i així evitem errors a l'hora d'introduir les dades. Les opcions es carreguen des de Python utilitzant `Status` i `Priority`.

Hem utilitzat el blau per als botons i les etiquetes, i el blanc per als camps del formulari. També hem ajustat els espais i les mides perquè els camps quedin ben ordenats. A la part inferior hem posat el botó Crear incidencia, ja que és l'última acció que ha de fer l'usuari després d'omplir el formulari.

### Connexió amb Python

Des de `main_window.py` hem connectat el botó de crear una nova incidència amb el formulari. Quan l'usuari desa les dades, aquestes s'envien a `IncidentService`, que s'encarrega de crear la incidència. També hem afegit missatges per informar si s'ha desat correctament o si hi ha hagut algun error. Un cop creada, s'actualitza el llistat de la finestra principal.

### Problemes que hem tingut durant el desenvolupament

Durant les primeres proves vam tenir problemes amb les rutes dels fitxers i amb la càrrega de la interfície. El disseny inicial del formulari es va guardar a `prova.ui` i vam generar el fitxer `ui_kev_mainwindow.py` a partir d'aquest. Vam haver de revisar l'organització dels fitxers i la connexió amb `main_window.py` perquè es carregués el disseny correctament.

Els fitxers amb els quals vam treballar en aquesta primera versió del formulari van ser `prova.ui`, `ui_kev_mainwindow.py`, `main_window.py`, `models.py` i `services.py`.

## Pila tecnica

- Python 3.10
- PySide6
- JSON local com a persistencia minima
- `unittest` per proves de la part no visual
- `pytest` i `pytest-qt` per proves GUI de components

## Posada en marxa

```powershell
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -r requirements.txt
cd gestor_incidencies
python main.py
```

## Proves

```powershell
cd gestor_incidencies
python -m unittest discover -s tests -t ..
$env:QT_QPA_PLATFORM='offscreen'; python -m pytest tests/test_badge_estat_incidencia.py -q -p no:cacheprovider
```

## Component RA3

El projecte inclou una base executable per RA3:

```text
gestor_incidencies/ui/components/
  badge_estat_incidencia.py
gestor_incidencies/tests/
  test_badge_estat_incidencia.py
```

`BadgeEstatIncidencia` es un component PySide6 petit i reutilitzable. Mostra l'estat d'una incidencia, te estat per defecte, exposa `get_estat()` i `set_estat()`, actualitza el text i estil visual, i emet senyals quan canvia l'estat o quan l'usuari hi fa clic.

## Relacio amb els RA

| RA | Us inicial del projecte |
| --- | --- |
| RA1 | Analisi de components, estructura de finestres, widgets, esdeveniments i projecte PySide6. |
| RA2 | Possible ampliacio amb captura multimedia o reconeixement com a funcionalitat complementaria, sense fer-la obligatoria. |
| RA3 | Component visual `BadgeEstatIncidencia`, API minima, senyals i proves GUI amb `pytest-qt`. |
| RA4 | Prototip navegable previ en Figma i revisio d'usabilitat sobre el flux d'incidencies. |
| RA5 | Exportacio d'informes amb Jupyter, pandas i matplotlib a partir del JSON d'incidencies. |
| RA6 | Documentacio tecnica i publicacio amb MkDocs Material. |
| RA7 | Empaquetat amb PyInstaller. |
| RA8 | Revisio de qualitat, accessibilitat, proves, manteniment i GitHub. |

## Notes d'autoria

El codi es propi del curs. Les aplicacions reals conegudes nomes s'utilitzen com a exemples d'analisi conceptual d'interficie i experiencia d'usuari.
