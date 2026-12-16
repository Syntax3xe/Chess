from array import array

#colors need to be tested but for now this is fine to look at
red :str = "FF0000"
green :str = "00FF00"
blue :str = "0000FF"
teal :str = "00FFFF"
yellow :str = "FFFF00"
white :str = "FFFFFF"
black :str = "000000"

# From HEX RGB color format to a [255, 255, 255] format
def toHex (color):
	return [int(color[i:i + 2], 16) for i in range(0, len(color), 2)]
	
capture = toHex(red)
move = toHex(yellow)
lift = toHex(green)
sqblack = toHex(black)
sqwhite = toHex(white)

# The 64 square arangment of the classic checker board style
def lightCheckerBoard64():
	board = ["" for _ in range(64)]
	for i in range(len(board)):
		if i % 2 == 0:
			if 8 <= i < 16:
				board[i] = sqwhite
			elif 24 <= i <32:
				board[i] = sqwhite
			elif 40 <= i <48:
				board[i] = sqwhite
			elif 56 <= i < 64:
				board[i] = sqwhite	 
			else:	
				board[i] = sqblack
		if i % 2 == 1:
			if 8 <= i < 16:
				board[i] = sqblack
			elif 24 <= i <32:
				board[i] = sqblack
			elif 40 <= i <48:
				board[i] = sqblack
			elif 56 <= i < 64:
				board[i] = sqblack	 
			else:	
				board[i] = sqwhite
	return board

# Doubles the 64 array to 128
def ledToSend(array):
	led128 = ["" for _ in range(128)]
	for i in range(len(array)):
		if i < 8:
			led128[i] = array[i]
			led128[15-i] = array[i]
		elif 7 < i < 16:
			led128[8+i] = array[i]
			led128[39-i] = array[i]
		elif 15 < i < 24:
			led128[16+i] = array[i]
			led128[63-i] = array[i]
		elif 23 < i < 32:
			led128[24+i] = array[i]
			led128[87-i] = array[i]
		elif 31 < i < 40:
			led128[32+i] = array[i]
			led128[111-i] = array[i]
		elif 39 < i < 48:
			led128[40+i] = array[i]
			led128[135-i] = array[i]
		elif 47 < i < 56:
			led128[48+i] = array[i]
			led128[159-i] = array[i]
		else:
			led128[56+i] = array[i]
			led128[183-i] = array[i]
	return led128

# Algebraic notation converted to the index number needed
#
# CRASH FIX: this used to read square[0] and square[1] without checking
# them. A string shorter than 2 characters (e.g. "e") raised IndexError,
# and a non-digit rank (e.g. "ex") raised ValueError from int(). Any
# unknown file letter (e.g. "z9") also silently became file "a".
#
# Now the input is checked first. A bad square returns None instead of
# crashing, so whoever calls this must check for None before using it.
def location(square):
	files = "abcdefgh"
	ranks = "12345678"

	# Must be exactly a file letter followed by a rank number, like "e4".
	if not isinstance(square, str) or len(square) != 2:
		return None
	fileLetter = square[0].lower()
	rankDigit = square[1]
	if fileLetter not in files or rankDigit not in ranks:
		return None

	alg :int = files.index(fileLetter)    # a=0, b=1 ... h=7
	index :int = int(rankDigit) - 1       # rank 1 = row 0 ... rank 8 = row 7
	index = index * 8 + alg
	return index

# Standard starting position of the chess pieces	
def defaultBoard():
	pieceLocation = ["" for _ in range(64)]
	#pieceLocation[0] = "wR"
	#pieceLocation[1] = "wN"
	#pieceLocation[2] = "wB"
	#pieceLocation[3] = "wQ"
	#pieceLocation[4] = "wK"
	#pieceLocation[5] = "wB"
	#pieceLocation[6] = "wN"
	#pieceLocation[7] = "wR"
	#pieceLocation[8] = "wP"
	#pieceLocation[9] = "wP"
	#pieceLocation[10] = "wP"
	#pieceLocation[11] = "wP"
	#pieceLocation[12] = "wP"
	#pieceLocation[13] = "wP"
	#pieceLocation[14] = "wP"
	#pieceLocation[15] = "wP"
	
	#Test Pieces
	pieceLocation[40] = "wR"
	#pieceLocation[31] = "bP"
	
	#pieceLocation[63] = "bR"
	#pieceLocation[62] = "bN"
	#pieceLocation[61] = "bB"
	#pieceLocation[60] = "bK"
	#pieceLocation[59] = "bQ"
	#pieceLocation[58] = "bB"
	#pieceLocation[57] = "bN"
	pieceLocation[56] = "bR"
	#pieceLocation[55] = "bP"
	#pieceLocation[54] = "bP"
	#pieceLocation[53] = "bP"
	#pieceLocation[52] = "bP"
	#pieceLocation[51] = "bP"
	#pieceLocation[50] = "bP"
	#pieceLocation[49] = "bP"
	#pieceLocation[48] = "bP"
	
	return pieceLocation

# Initializing the board lighting. Probably would be easier as a single function	
boardLight64 = lightCheckerBoard64()
boardLight128 = ledToSend(boardLight64)

boardState = defaultBoard()

#Just in case it is needed
def kingLocation(piece):
	place :int
	
	for i in range(len(boardState)):
		if boardState[i] == piece:
			place = i
			return place

whiteKing = kingLocation("wK")
blackKind = kingLocation("bK")

# Recorded as an index		
lastMoved :int = 0

# What am I even doing here?
def pieceIdentify(index):
	pieceLocality = boardState[index]
	return pieceLocality

def colorChecker(name):
	pieceCharacter = name[0]
	return pieceCharacter

# CRASH FIX: the program used int(input(...)) directly. That crashed with
# ValueError on anything that isn't a whole number ("abc", "", "4.5") and
# with IndexError on numbers above 63. Negative numbers didn't crash, but
# Python lists accept them and count from the end, so -1 quietly meant
# square 63.
#
# This helper keeps asking until it gets a whole number from 0 to 63, so
# every caller can trust the value is a real square on the board.
def askSquare(prompt):
	while True:
		answer = input(prompt).strip()
		try:
			square = int(answer)
		except ValueError:
			print("Please enter a whole number from 0 to 63.")
			continue
		if 0 <= square <= 63:
			return square
		print("That square is off the board. Please enter 0 to 63.")

#Fuck
def liftedLegalMoves(where):
	legalMoves = [sqblack for _ in range(64)]
	piece = pieceIdentify(where)
	legalMoves[where] = lift
	boardLeftEdge = [0, 8, 16, 24, 32, 40, 48, 56]
	boardRightEdge = [7, 15, 23, 31, 39, 47, 55, 63]
	boardTopEdge = [56, 57, 58, 59, 60, 61, 62 ,63]
	boardBottomEdge = [0, 1, 2, 3, 4, 5, 6, 7]

	# CRASH FIX: lifting an empty square made piece == "", and the very
	# next line, piece[1], raised IndexError. An empty square has no
	# moves, so stop here. The caller (bottom of the file) also refuses
	# empty squares, but this guard keeps the function safe on its own.
	if piece == "":
		print("There is no piece on square", where)
		return

	#White Pawn
	if piece[1] == "P":
		# CRASH FIX: a white pawn on the top row (56-63) has no square in
		# front of it. where + 8, where + 7 and where + 9 are all past 63,
		# so pieceIdentify() raised IndexError. Skip the pawn's moves when
		# it's on the top row. (Promotion will handle that row later.)
		if piece[0] == "w" and where not in boardTopEdge:
			if pieceIdentify(where + 8) == "":
				legalMoves[where + 8] = move
				if 7 < where < 17 :
					if pieceIdentify(where + 16) == "":
						legalMoves[where + 16] = move
			if where not in boardLeftEdge:
				if pieceIdentify(where + 7) != "":
					if colorChecker(pieceIdentify(where + 7)) == "b":
						legalMoves[where + 7] = capture
			if where not in boardRightEdge:
				if pieceIdentify(where + 9) != "":
					if colorChecker(pieceIdentify(where + 9)) == "b":
						legalMoves[where + 9] = capture						
	
	#Black Pawn
		# Same problem mirrored for black: on the bottom row (0-7),
		# where - 8, where - 9 and where - 7 are negative. That didn't
		# crash, because negative list indexes count from the end, but it
		# lit up squares on the opposite side of the board. Skip it.
		if piece[0] == "b" and where not in boardBottomEdge:
			if pieceIdentify(where - 8) == "":
				legalMoves[where - 8] = move
				if 47 < where < 56 :
					if pieceIdentify(where - 16) == "":
						legalMoves[where - 16] = move
			if where not in boardLeftEdge:
				if pieceIdentify(where - 9) != "":
					if colorChecker(pieceIdentify(where - 9)) == "w":
						legalMoves[where - 9] = capture
			if where not in boardRightEdge:
				if pieceIdentify(where - 7) != "":
					if colorChecker(pieceIdentify(where - 7)) == "w":
						legalMoves[where - 7] = capture	
	
	#white Rook
	if piece[1] == "R":
		upCounter :int= 0
		leftCounter = 0
		rightCounter = 0
		downCounter = 0

		if piece[0] == "w":
			#UP ---------------------------------------------
			if where not in boardTopEdge:
				for upCounter in range(8):
					if pieceIdentify((upCounter + 1)*8 + where) != "":
						if colorChecker(pieceIdentify((upCounter + 1)*8 + where)) == "b":
							legalMoves[(upCounter + 1)*8 + where] = capture
							break
						else:
							break
					else:
						legalMoves[(upCounter + 1)*8 + where] = move
						if ((upCounter + 1)*8 + where) in boardTopEdge:
							break

			# CRASH FIX: LEFT and RIGHT were copied from the pawn capture
			# code, so they looked at where + 7 and where + 9. Those are
			# the diagonal squares one row up, not the squares beside
			# the rook. On the top row (56-63) they are past 63, so a
			# white rook there raised IndexError (e.g. 56 + 9 = 65).
			#
			# A rook slides sideways along its own row, one square at a
			# time (where - 1 for left, where + 1 for right). It keeps
			# going until it hits the edge of the board or a piece. It can
			# capture a black piece but stops in front of a white one.
			# The edge check runs before each step, so the index never
			# leaves the rook's row and can't go off the board.

			#LEFT
			square = where
			while square not in boardLeftEdge:
				square -= 1
				target = pieceIdentify(square)
				if target == "":
					legalMoves[square] = move
					continue
				if colorChecker(target) == "b":
					legalMoves[square] = capture
				break

			#RIGHT
			square = where
			while square not in boardRightEdge:
				square += 1
				target = pieceIdentify(square)
				if target == "":
					legalMoves[square] = move
					continue
				if colorChecker(target) == "b":
					legalMoves[square] = capture
				break
			#DOWN
	#White Knight
	
	#White Bishop
	
	#White Queen
	
	#white King
	
	moveLights = ledToSend(legalMoves)
	print(moveLights)
	# CRASH FIX: askSquare() replaces int(input(...)). A typo or a
	# number above 63 used to crash on the next line.
	dropped = askSquare("enter piece to be placed: ")
	boardState[dropped] = boardState[where]
	boardState[where] = ""
	checkerReset = ledToSend(boardLight64)
	print(checkerReset)
	print(boardState)
	
	
	
print(boardState)			
# CRASH FIX: askSquare() makes sure the input is a number from 0 to 63.
# The loop also refuses empty squares, which used to crash
# liftedLegalMoves() with an IndexError.
lifted = askSquare("enter piece to be lifted: ")
while pieceIdentify(lifted) == "":
	print("There is no piece on that square. Pick a square with a piece.")
	lifted = askSquare("enter piece to be lifted: ")
liftedLegalMoves(lifted)

#re-wrote the conversion of the 64 array to the future 128 wired led strip
#testarray64 = [i for i in range(64)]
#print(testarray64)
#testarray128 = ledToSend(testarray64)
#print(testarray128)				
		
