#!/bin/bash

set -eu

# fof
events=("fyziklani" "dsef")
versions=("" "_white" "_black")

for event in "${events[@]}"; do
    for year in {2026..2035}; do
        echo "Generating year ${year} of ${event}"
        for version in "${versions[@]}"; do
            echo "Version ${version}"
            outfile="${event}/out/${year}/${event}${year}_logo${version}"
            python3 replaceYear.py "${event}/original/${event}_logo${version}.svg" --year "${year}" --output "${outfile}.svg"

            # set correct bounding box
            # DPI 288 equals to a high of 750px from the original SVG
            inkscape \
                --export-area-drawing \
                --export-text-to-path \
                --export-dpi 288 \
                --export-plain-svg \
                --export-filename="${outfile}" \
                --export-type="png,pdf,svg" \
                "${outfile}.svg"
        done
    done
done
