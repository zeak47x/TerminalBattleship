import random
import time

coordinates = ['A1', 'A2', 'A3', 'A4', 'A5', 'B1', 'B2', 'B3', 'B4', 'B5','C1', 'C2', 'C3', 'C4', 'C5', 'D1', 'D2', 'D3', 'D4', 'D5']

class Player:
    def __init__(self, name):
        self.name = name
        self.ships = []
    
    def place_ships(self):
        self.ships = random.sample(coordinates, 5)
        player_ships = self.ships
        msg = f'Your ships are located here: {player_ships}'
        return msg
         

# Player = Player("Player1")
# print(Player.place_ships())



class Cpu:
    def __init__(self):
        self.ships = []
        self.cpu_moves = []
    
    def place_ships(self):
        self.ships = random.sample(coordinates, 5)
        enemy_ships = self.ships

class Game_loop:
    def __init__(self, player, cpu):
        self.player = player
        self.cpu = cpu
    def start_game(self):
        player = self.player
        cpu = self.cpu
        player.place_ships()
        cpu.place_ships()
        print(f"Starting game between {self.player.name} and CPU")
        game_running = True
        
        while game_running == True:
            win = False

            making_move = True
            while making_move == True:
                player_move = input('Enter coordinates (exp: A1): ').upper()
                if player_move in cpu.ships:
                    print('Hit!')
                    cpu.ships.remove(player_move)
                    making_move = False
                elif player_move not in coordinates:
                    print('Invalid coordinates, try again.')
                    making_move = True
                else:
                    print('Miss!')
                    making_move = False
                if len(cpu.ships) == 0:
                    win = True
                    print('You win!')
                    game_running = False
                    break

            time.sleep(1)
            
            while making_move == False and win == False:
                print("CPU's turn...")
                cpu_list = [move for move in coordinates if move not in cpu.cpu_moves] # Tracks cpu moves so CPU can't repeat itself.
                cpu_move = random.choice(cpu_list)
                print(f'CPU chose: {cpu_move}')
                #cpu.cpu_moves.append(cpu_move)
                #print(f'Moves made by CPU {cpu.cpu_moves}')
                if cpu_move in player.ships:
                    print('CPU Hit!')
                    player.ships.remove(cpu_move)
                    making_move = True
                else:
                    print('CPU Miss!')
                    making_move = True
                if len(player.ships) == 0:
                    print('You lose!')
                    game_running = False
                    break
                    
                    

starting_game = Game_loop(Player("Player1"), Cpu())
starting_game.start_game()