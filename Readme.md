# Description

This script is a pet script that finds recursively squares
to fill a square with a circle hole inside.

[![CI](https://github.com/gjacquenot/SquareFilling/actions/workflows/ci.yml/badge.svg)](https://github.com/gjacquenot/SquareFilling/actions/workflows/ci.yml)

It requires Python 3.11 or newer, and the matplotlib library to create images.

Gif animation also requires [ImageMagick](https://imagemagick.org).

# Installation

    python -m pip install .

# Usage

Get started by running `python square_filling.py --help`.

      _______________________________________________
     |               ,,ggddY""""Ybbgg,,              |
     | square    ,agd""'              `""bg,   square|
     |        ,gdP"                       "Ybg,      |
     |      ,dP"                             "Yb,    |
     |   ,dP"                                 "Yb,   |
     |  ,8"                                     "8,  |
     | ,8'                                       `8, |
     |,8'                                         `8,|
     |d'                                           `b|
     |8                                             8|
     |8                                             8|
     |8                                             8|
     |8                                             8|
     |Y,                                           ,P|
     |`8,                                         ,8'|
     | `8,                                       ,8' |
     |  `8a                                     a8'  |
     |   `Yba                                 adP'   |
     |     "Yba                             adY"     |
     |       `"Yba,                     ,adP"'       |
     |          `"Y8ba,             ,ad8P"'          |
     | square       ``""YYbaaadPP""''     square     |
     |------------------------------------------------


    python square_filling.py --help
    usage: square_filling.py [-h] [-n LEVEL] [-p] [-r RADIUS] [-s] [-c]
                             [-f FILTER] [-o OUTPUT] [--colormap COLORMAP]

    Create squares in the space between the bottom left quarter of a circle and
    the surrounding square. The algorithm is recursive: one defines the recursion
    level.

    options:
      -h, --help           show this help message and exit
      -n, --level LEVEL    Number of recursion levels
      -p, --plot           Boolean used to display result. Require matplotlib
      -r, --radius RADIUS  Circle radius
      -s, --symmetry       Boolean used to create the 4 quarters
      -c, --csv            Boolean used to display result as a CSV table
      -f, --filter FILTER  Relative tolerance under which squares are not
                           exported. Default will export all squares
      -o, --output OUTPUT  Name of the generated file. Use --plot to display the
                           result on screen.
      --colormap COLORMAP  Name of the matplotlib colormap to use.

# Examples

    python square_filling.py -n 12  -f 0.005 -o pSet3.gif --colormap jet -s

![](images/pSet.gif)

![](images/pSet3.gif)

# Development

    python -m pip install -e ".[dev]"
    ruff check .
    pytest
