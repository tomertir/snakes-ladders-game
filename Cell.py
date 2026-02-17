
from CellUpdateError import *
class Cell:

    def __init__(self, position, cell_type="R"):
        if type(position)!=int:
            raise TypeError
        if cell_type not in ["R","L","S"]:
            raise ValueError
        self.position=position
        self.cell_type= cell_type
        self.next=None
        self.leap=None


    def update_next(self, next_cell):
        if type(next_cell) != Cell:
            raise CellUpdateError
        elif next_cell.position != self.position+1:
            raise ValueError
        else:
            self.next=next_cell

    def update_leap(self, leap):
        if self.cell_type == "R":
            raise CellUpdateError
        if self.cell_type == "L":
            if leap.position>self.position:
                self.leap=leap
            else:
                raise CellUpdateError
        if self.cell_type == "S":
            if leap.position < self.position:
                self.leap = leap
            else:
                raise CellUpdateError

    def update_type(self, type):
        self.cell_type=type



    def __repr__(self):
        leap_str = ""
        if self.cell_type !="R":
            leap_str= self.leap.position
        op= f"{self.position}:{self.cell_type}->{leap_str}"
        return op


