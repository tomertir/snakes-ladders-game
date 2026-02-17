from Board import *
from Dice import *
from Player import *


class Game:
    def __init__(self, board_width, board_height, snakes_ladders, game_players = ["Omri", "Tal"]):
        try:
            self._board = Board(board_width, board_height, snakes_ladders)
        except ValueError:
            print('Invalid type for one of the following argument: board_width, board_height, snakes_ladders')
            self._board = Board()
            game_players = ["Omri", "Tal"]
        self._dice=Dice()
        self._players = []
        if game_players:
            results = [player.isalpha() for player in game_players]
            if results:
                for player_name in game_players:
                    self._players.append(Player(player_name,self._board))
            else:
                self._players.append(Player("Omri", self._board))
                self._players.append(Player("Tal", self._board))
        else:
            self._players.append(Player("Omri", self._board))
            self._players.append(Player("Tal", self._board))

        self.winner=None

    def play_turn(self):
        moves={}
        for player in self._players:
            d=self._dice.roll()
            print(f"{player.name} rolled a {d}.")
            move= player.move(d)
            player_position=player.position.position
            if player_position in moves:
                old_player= moves[player_position]
                old_player.position=self._board.get_grid()
                print(f"2 players on the same cell, moving {old_player.name} to the 1st cell")
            moves[player_position]=player
            if not move:
                print(player)
            else:
                print(player)
                print("game over")
                self.winner=player
                break


    def run_game(self):
        print("Game Board:")
        print(self._board)
        print("Starting the game!")
        turns=0
        while not self.winner:
            turns+=1
            self.play_turn()
        print(f"{self.winner.name} reached the end and wins!")
        return self.winner,turns

    def solve(self):
        start = self._board.get_grid()
        goal = len(self._board)
        visited = []
        return self.shortest_path_rec(start, [], visited, goal)

    def shortest_path_rec(self, cur_cell, path, visited, goal):
        if cur_cell in visited:
            return None
        if cur_cell.position == goal:
            return path + [cur_cell.position]

        visited.append(cur_cell)
        path.append(cur_cell.position)


        shortest_path = None
        next_cell = cur_cell.next
        if next_cell:

            path_without_leap = self.shortest_path_rec(next_cell, path[:], visited[:], goal)
            if path_without_leap:
                shortest_path = path_without_leap


            if next_cell.leap:
                path.append(cur_cell.next.position)
                leap_cell = next_cell.leap
                path_with_leap = self.shortest_path_rec(leap_cell, path[:], visited[:], goal)
                if path_with_leap:

                    if not shortest_path or len(path_with_leap) < len(shortest_path):
                        shortest_path = path_with_leap


        return shortest_path

    def __repr__(self):
        op= f"Game(players={self._players},\nboard={self._board}\n****winner={self.winner if self.winner else 'game is still going on....'}****)"
        return op

game = Game(2, 2, 2, ["Shir"])
game.play_turn()
print(game.run_game())
path = game.solve()
print(path, f"\nTest result for shortest path {path == [1, 2, 3, 4, 5, 6, 24, 25]}")
add_game = Game(6, 6, snakes_ladders={"L": {5: 18, 10: 33, 14: 25}, "S": {34: 9, 32: 16, 22: 12, 19: 17}},
                game_players=["Tal", "Yuval"])
add_game.play_turn()
print(add_game.run_game())
path = add_game.solve()
print(path, f"\nTest result for shortest path {path == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 33, 34, 35, 36]}")


        
