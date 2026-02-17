from sys import flags

from Dice import *
from Board import *


class Player:
    def __init__(self, name, board):
        if name:
            if name.isalpha():
                self.name= name
        else:
         raise ValueError
        if isinstance(board,Board):
            self.board=board
        else:
            raise ValueError
        self.position= None
        self.num_turns=0

    def __repr__(self):
        op= f"Player(name={self.name}, position={self.position})"
        return op

    def move(self, roll):

        for i in range(roll):
            if self.position is None:
                self.position = self.board.get_grid()
                continue
            elif self.position.position>=len(self.board):
                return True
            self.position=self.position.next

        if self.position.cell_type != "R":
            self.position = self.position.leap
        if self.position.position==len(self.board):
            return True
        return False

