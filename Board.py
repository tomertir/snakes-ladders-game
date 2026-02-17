
from Cell import *
class Board:

    def __init__(self, board_width=5, board_height=5, snakes_ladders= {'L':{3:9, 5:11, 6:24},'S':{20:4, 16:2, 18:10}}):
        if isinstance(board_width,int):
            if board_width>4:
                self.board_width = board_width
            else:
                raise ValueError("Invalid value")
        else:
            raise TypeError
        if isinstance(board_height,int):
            if board_height >= board_width:
                self.board_height = board_height
            else:
                raise ValueError("Invalid value")
        else:
            raise TypeError("Invalid value")
        if len(snakes_ladders)!=2:
            raise ValueError("Invalid value")
        elif set(snakes_ladders.keys()) != {'L', 'S'}:
            raise ValueError("Invalid value")
        elif snakes_ladders["L"] and snakes_ladders["S"]:
            for key,value in snakes_ladders["L"].items():
                if key>value:
                    raise ValueError("Invalid value")
            for key,value in snakes_ladders["S"].items():
                if key<value:
                    raise ValueError("Invalid value")
        else:
            raise ValueError("Invalid value")
        all_values=[]
        all_keys=[]
        for key, value in snakes_ladders.items():
            all_values.extend(value.values())
            all_keys.extend(value.keys())
        is_duplicate=False
        value_as_key=False
        for value in all_values:
            if all_values.count(value)>1:
                is_duplicate=True
                break
        for value in all_values:
            if value in all_keys:
                value_as_key=True
                break
        if value_as_key or is_duplicate:
            raise ValueError("Invalid value")
        else:
            self.snakes_ladders = snakes_ladders
        self._size= int(board_width*board_height)
        self.len =0

        self._grid = None
        for i in range(self._size):
            new_cell = Cell(i + 1,)
            if self._grid is None:
                self._grid = new_cell
            else:
                curr = self._grid
                while curr.next:
                    curr = curr.next
                curr.update_next(new_cell)
            self.len += 1


        for key, value in snakes_ladders.items():
            for inner_key, inner_value in value.items():
                change_s= self.get_item_at(inner_key)
                change_e = self.get_item_at(inner_value)
                change_s.update_type(key)
                change_s.update_leap(change_e)


    def get_item_at(self, position):
        if position < 1 or position > self._size:
            raise IndexError
        p = self._grid
        for _ in range(position-1):
            p = p.next
        return p

    def __iter__(self):
        self.current = self.get_grid()
        return self

    def __next__(self):
        if self.current is None:
            raise StopIteration
        else:
            cell= self.current
            self.current=self.current.next
            return cell

    def __repr__(self):
        board_repr = ""
        ladder_snake_positions = {}  # Dictionary to map ladders and snakes to their destinations

        # Collect ladder and snake positions
        for cell in self:
            if cell.cell_type in {"L", "S"}:
                ladder_snake_positions[cell.position] = (
                    cell.leap.position,
                    cell.cell_type,
                )

        for row in range(self.board_height):
            row_repr = ""
            for col in range(self.board_width):
                cell_num = row * self.board_width + col + 1
                if cell_num in ladder_snake_positions:
                    target, cell_type = ladder_snake_positions[cell_num]
                    if cell_type == "L":
                        row_repr += f"[L{cell_num:02d}->{target:02d}]"
                    elif cell_type == "S":
                        row_repr += f"[S{cell_num:02d}->{target:02d}]"
                else:
                    row_repr += f"[{cell_num:02d}]"
            board_repr = row_repr + "\n" + board_repr  # Reverse row order to mimic game style
        return board_repr

    def get_grid(self):
        return self._grid

    def __len__(self):
        return self._size



