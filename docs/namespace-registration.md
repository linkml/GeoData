# Namespace Registration

The schema base URI is `https://w3id.org/linkml/geodata`. This page documents
the steps required to make that URI persistently resolvable and to register
the schema with relevant earth science communities.

## W3ID persistent URI

W3ID (Permanent Identifiers for the Web) provides redirect infrastructure for
persistent URIs. Resolution of `https://w3id.org/linkml/geodata` requires a
PR to the [perma-id/w3id.org](https://github.com/perma-id/w3id.org) repository
adding a redirect configuration under `linkml/geodata/`.

### `.htaccess` content

Create the file `linkml/geodata/.htaccess` in the w3id.org repository with
the following content:

```apache
Options +FollowSymLinks
RewriteEngine on

# Redirect schema term URIs to the GitHub Pages element documentation
RewriteCond %{HTTP_ACCEPT} text/html
RewriteRule ^(.*)$ https://linkml.github.io/GeoData/elements/$1 [R=303,L]

# Redirect to schema YAML for machine clients requesting RDF
RewriteCond %{HTTP_ACCEPT} application/rdf\+xml [OR]
RewriteCond %{HTTP_ACCEPT} text/turtle [OR]
RewriteCond %{HTTP_ACCEPT} application/ld\+json
RewriteRule ^(.*)$ https://raw.githubusercontent.com/linkml/GeoData/main/src/geodata/schema/geodata.yaml [R=303,L]

# Default: redirect to documentation home
RewriteRule ^$ https://linkml.github.io/GeoData/ [R=303,L]
RewriteRule ^(.*)$ https://linkml.github.io/GeoData/ [R=303,L]
```

### Submission steps

1. Fork [perma-id/w3id.org](https://github.com/perma-id/w3id.org)
2. Create the directory `linkml/geodata/` (if the `linkml/` directory does
   not already exist, create it too with its own `.htaccess`)
3. Add the `.htaccess` file above
4. Open a pull request with a brief description of the schema

## Community registrations

### ESIP (Earth Science Information Partners)

Register the schema with the ESIP Community Ontology Repository (COR) or as
an ESIP product via the [ESIP Cluster](https://www.esipfed.org/). Contact the
Semantic Technologies Committee.

**Required information:**
- Schema URI: `https://w3id.org/linkml/geodata`
- Documentation: `https://linkml.github.io/GeoData/`
- Repository: `https://github.com/linkml/GeoData`
- License: BSD-3-Clause
- Domain: Earth science observation and sample data

### AGU (American Geophysical Union)

Submit to the [AGU Data Leadership Program](https://www.agu.org/Learn-and-Develop/Learn/Scholarly-Publishing/Data-and-Software-for-Authors)
or notify via the Earth and Space Science Informatics section.

### OGC (Open Geospatial Consortium)

The schema aligns with OGC standards (SOSA, GeoSPARQL, Simple Features).
Submit a notification to the OGC Architecture Board or the Observations &
Measurements Standards Working Group (OMS SWG), noting the OGC SF geometry
hierarchy implementation.

**Relevant OGC standards used:**
- OGC SOSA (W3C/OGC): `http://www.w3.org/ns/sosa/`
- OGC GeoSPARQL: `http://www.opengis.net/ont/geosparql#`
- OGC Simple Features (06-103r4): `http://www.opengis.net/ont/sf#`
