#--------STATE AND VALIDATION ON PLATEAU ONLY---------
# #1. 4X4 BOARD 
def create_board():
  board = []
  for i in range(4):
    board.append([None]*4)  ### i once, [none] appended in [] 4 times. then next i =2. so i=1 big [], inside 4 times is small []
  return board

#2. definir les PIECES 
class Piece:
  def __init__(self, couleur, forme, sommet, hauteur):  #__init__ cuz obj changes-16 diff possibilities. not une seule obj
    self.couleur = couleur
    self.forme = forme
    self.sommet = sommet 
    self.hauteur = hauteur

couleurs = ("claire", "foncee")
formes = ("ronde", "carree")
sommets = ("plein", "creux")
hauteurs = ("haute", "basse")
#2-1. creer des 16 PIECES 
pieces_disponibles = []
for c in couleurs :
  for f in formes:
    for s in sommets:
      for h in hauteurs: 
        pieces_disponibles.append(Piece(c,f,s,h))   ###comeback cuz i didnt think this myself 

# Definir Board
class Board:
  def __init__(self, pieces_disponibles): #initiates - INITIAL SET UP!!! : look into initial board setup & dispo pieces
    self.board = create_board() #??why not self.board = board 
    self.pieces_disponibles = list(pieces_disponibles) #anything under __init__ : initial values only ; ***self.board = ... inside __init__ simply creates a slot/attribute on that object. It doesn't make that slot frozen or constant. it later changes in methodes. 
#3. Verifier si la piece choisi est dispo
  def verifie_pieces_dispo(self, piece):
    return piece in self.pieces_disponibles #return pience IN -> if inside,get returned. if not, returns FALSE!! RETURN T OR F
#4. Verifier si coordonnee où le joueur choisi est dispo
  def verifie_coordonnee_dispo(self, board, row, col): #coordonnee = board[row][col]
    return board[row][col] 

#5. #6. Final board occupation : placer la piece , remove from pices_disponibles, 

  
  

