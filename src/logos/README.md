# Dynamická loga

Textové verze SVG log pro Fyziklání a DSEF, aby bylo možné exportovat varianty s roky.
Pro další roky stačí vyměnit hodnoty let v `generate.sh` a spustit jej.

## Prerekvizity

- `python3`
- `inkscape`

## SVG

- elementy jsou označeny s ID
- pro změnu roku je potřeba změnit obsah elementu s ID `logo-year`

- style
  - určuje styly pro samotné logo
  - class "cls-box" = výplň za logem
  - class "cls-logo" = výplň loga

## replaceYear.py

```
usage: replaceYear.py [-h] --year [YEAR] --output [OUTPUT] input

positional arguments:
  input              Input SVG file

options:
  -h, --help         show this help message and exit
  --year [YEAR]      Year to set in logo-year element
  --output [OUTPUT]  Output file
```

## generate.sh

Hromadně spustí `process.py` a vygeneruje roky uvedené v něm. Výsledné SVG
převádí fonty na křivky, tedy soubory lze použít samostatně.
