#all about checking the game state and checking if win or not 
#also gotta check if the piece is still available in the pool 
# 1.putting on the board 
#given data (given a piece)
#click on where i wanna place my piece
#2.win or na?
#assign true or false values and if all true, good.
  
'''
1. represent a piece : each piece has 4 attributes 
2. represent the board 
3. track available pieces : list or set 
4. win rule 

'''
class Piece:
  def __init__(self, couleur, forme, sommet, hauteur): #__init__ always runs 
    self.couleur = couleur 
    self.forme = forme
    self.sommet = sommet
    self.hauteur = hauteur
  def position(self, new_position): #only runs when the function is called
    self.new_position = new_position 