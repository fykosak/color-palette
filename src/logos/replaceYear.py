#!/usr/bin/env python3
import sys
import os
import argparse

from lxml import etree


def load_svg_root(input_path):
    """Loads SVG file and returns XML root element using XML parsing."""
    with open(input_path, "r", encoding="utf-8") as f:
        content = f.read()
        parser = etree.XMLParser(recover=True, remove_blank_text=False)
        return etree.fromstring(content.encode("utf-8"), parser)


def update_year(root, year):
    """Finds element with id 'logo-year' and replaces its text content with the given year."""
    year_elems = root.xpath("//*[@id='logo-year']")
    for elem in year_elems:
        elem.text = str(year)


def save_svg(root, output_path):
    """Saves XML tree to output file path."""
    tree = root.getroottree()
    tree.write(output_path, encoding="utf-8", xml_declaration=True, pretty_print=False)


def process_svg(input_path, output_path, year):
    output_path = os.path.normpath(output_path)

    # Load SVG
    svg = load_svg_root(input_path)

    # Update year
    year_elems = svg.xpath("//*[@id='logo-year']")
    for elem in year_elems:
        elem.text = str(year)

    # Ensure output directory
    output_dir = os.path.dirname(output_path)
    os.makedirs(output_dir, exist_ok=True)

    # Save to output
    svg.getroottree().write(
        output_path, encoding="utf-8", xml_declaration=True, pretty_print=False
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--year", nargs="?", help="Year to set in logo-year element", required=True)
    parser.add_argument("--output", nargs="?", help="Output file", required=True)
    parser.add_argument("input", help="Input SVG file")
    args = parser.parse_args()

    input_file = args.input
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found.")
        sys.exit(1)

    process_svg(input_file, args.output, args.year)


if __name__ == "__main__":
    main()
