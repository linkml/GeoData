# Earth Science Data Schema

A linked data schema for describing the data holdings of diverse earth science
repositories. The schema centres on a small set of interoperable core classes
and aligns with established community standards for maximum cross-repository
discoverability.

## Core classes

| Class | Description | Maps to |
|---|---|---|
| `Measurement` | A single observed value at a location and time — the atomic unit of the schema | `sosa:Observation` |
| `Specimen` | A discrete physical object collected from the environment and subsequently measured | `sosa:Sample`, `isam:PhysicalSample` |
| `TimeSeries` | An ordered collection of `Measurement` objects varying over time | `sosa:ObservationCollection` |
| `Profile` | Measurements ordered by depth or elevation at a fixed location (CTD cast, borehole, soil core) | `sosa:ObservationCollection` |
| `Transect` | Measurements ordered by position along a spatial line (ship track, vehicle transect) | `sosa:ObservationCollection` |
| `AggregateObservation` | A derived value produced by applying a statistical function to a set of measurements | `sosa:Observation` |
| `Dataset` | A named, curated collection of measurements and collections | `schema:Dataset` |
| `Geolocation` | A spatial location: point, typed OGC geometry, or named place | `geo:Feature` |
| `Geometry` | OGC Simple Features geometry hierarchy (Point, LineString, Polygon, …) | `sf:Geometry` |

## Standards alignments

The schema provides SSSOM cross-schema mapping files for:

- **W3C SOSA/SSN** — foundational observation model (class URIs)
- **Science on Schema.org** — dataset discovery via Google Dataset Search
- **Internet of Samples (iSamples)** — specimen metadata and material vocabulary
- **NMDC / MIxS** — microbiome and environmental sample interoperability
- **GeoLink** — oceanographic and earth science repository discovery
- **SoTerML / GLoSIS (ISO 28258)** — soil profile and terrain data
- **OGC Simple Features (06-103r4)** — typed geometry hierarchy
- **GeoJSON (RFC 7946)** — `geom_geojson` slot (`geo:asGeoJSON`) on all `Geometry` subclasses
- **GeoParquet / WKB** — `geom_wkb` slot (`geo:asWKB`) and `bbox` slot on all `Geometry` subclasses; uses GeoSPARQL 1.1 property URIs

## Quick links

- [Schema elements](elements/index.md) — auto-generated class and slot reference
- [GitHub repository](https://github.com/linkml/GeoData)
- [JSON-LD examples](https://github.com/linkml/GeoData/tree/main/examples/jsonld)
- [SHACL shapes](https://github.com/linkml/GeoData/tree/main/project/shacl/geodata.shacl.ttl)
- [SSSOM mapping files](https://github.com/linkml/GeoData/tree/main/mappings)
