# About

## What this schema is for

Earth science data is held across thousands of repositories — ocean data centres,
soil survey archives, atmospheric monitoring networks, geological surveys,
ecological observatories — each with its own data model, vocabulary, and
serialisation format. Discovering and integrating measurements across these
repositories requires a common conceptual model that is expressive enough to
capture the diversity of earth science observations while remaining simple
enough for practical adoption.

This schema provides that model. It is intentionally minimal at its core
(`Measurement`, `Specimen`, `TimeSeries`, `Dataset`) and extensible via
typed subclasses and controlled vocabularies. It is designed to be adopted
incrementally: a repository can start by mapping its key fields to the core
classes and add richer alignment over time.

## Design decisions

**LinkML as the schema language.** LinkML generates JSON Schema, JSON-LD
context, OWL, SHACL, Python dataclasses, Pydantic models, TypeScript, and
Java from a single YAML source. This means adopters can work in their
preferred technology stack without maintaining separate schema definitions.

**SOSA/SSN as the observation foundation.** `Measurement` maps to
`sosa:Observation`; `Specimen` maps to `sosa:Sample`;
`MeasurementCollection` maps to `sosa:ObservationCollection`. SOSA is an
OGC/W3C standard already adopted by several earth science communities, and
using it as the class URI layer ensures semantic interoperability with any
SOSA-aware system without requiring use of the full SSN ontology.

**ENVO for the environmental matrix.** The `matrix` slot uses a dynamic
enumeration over all subclasses of ENVO:00010483 ("environmental material"),
resolved at schema generation time. This keeps the matrix vocabulary in sync
with ENVO releases automatically and ensures the same ENVO CURIEs work in
MIxS `env_medium` without translation.

**OGC Simple Features for geometry.** The geometry type hierarchy from OGC
06-103r4 (Figure 1) is implemented as first-class LinkML classes mapped to
`sf:` URIs. This complements GeoSPARQL (`geo:Feature → geo:hasGeometry →
geo:Geometry`) and allows typed spatial reasoning beyond plain WKT strings.
Every `Geometry` subclass carries four serialisation slots using GeoSPARQL 1.1
property URIs: `geom_wkt` (`geo:asWKT`), `geom_geojson` (`geo:asGeoJSON`,
RFC 7946, longitude-first coordinate order), `geom_wkb` (`geo:asWKB`,
base64-encoded WKB for GeoParquet), and `bbox` (`geo:hasBoundingBox`,
`[minLon, minLat, maxLon, maxLat]`).

**QUDT for units.** The `unit` slot accepts QUDT unit URIs/CURIEs
(`unit:DEG_C`, `unit:M-PER-SEC`, etc.) directly. QUDT is machine-readable,
covers the full range of scientific units, and is linked to SI definitions.

## Namespace

The schema base URI is `https://w3id.org/linkml/geodata`. All class and
slot terms are minted under this namespace. Persistent resolution is provided
via W3ID (see [namespace registration](namespace-registration.md)).

## Standards alignments summary

| Standard | Coverage | Mapping file |
|---|---|---|
| W3C SOSA/SSN | Class URIs (Measurement, Specimen, TimeSeries) | Built into schema |
| OGC Simple Features | Geometry class hierarchy | Built into schema |
| Science on Schema.org | Dataset, Measurement, Specimen, all key slots | `mappings/soso_mapping.sssom.tsv` |
| Internet of Samples | Specimen, SpecimenTypeEnum, ENVO→mat: vocabulary | `mappings/isamples_mapping.sssom.tsv` |
| NMDC / MIxS | Specimen, matrix→env_medium, env context triad | `mappings/nmdc_mapping.sssom.tsv` |
| GeoLink | Dataset, Geolocation, Transect, provenance slots | `mappings/geolink_mapping.sssom.tsv` |
| SoTerML / GLoSIS (ISO 28258) | Profile, Measurement (soil), depth→horizon | `mappings/soterml_mapping.sssom.tsv` |

## License

BSD-3-Clause. See [LICENSE](https://github.com/linkml/GeoData/blob/main/LICENSE) for details.
