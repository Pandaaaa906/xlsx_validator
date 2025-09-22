from typing import Annotated, Union

from PIL.Image import Image
from openpyxl.cell import Cell, ReadOnlyCell
from openpyxl.cell.read_only import EmptyCell
from openpyxl_image_loader import SheetImageLoader
from pydantic import BeforeValidator


def extract_cell_value(v):
    if v and not isinstance(v, (Cell, ReadOnlyCell, EmptyCell)):
        return v
    return v.value


def extract_cell_image(v):
    v = extract_cell_value(v)
    sheet = v.parent
    img_loader = SheetImageLoader(sheet)
    coord = f'{v.column_letter}{v.row}'
    if not img_loader.image_in(coord):
        return
    return img_loader.get(coord)

AllValueType = Union[str, int, float]


type TextCell[AllValueType] = Annotated[
    AllValueType,
    BeforeValidator(extract_cell_value),
]


ImageCell = Annotated[
    Image,
    BeforeValidator(extract_cell_image),
]

