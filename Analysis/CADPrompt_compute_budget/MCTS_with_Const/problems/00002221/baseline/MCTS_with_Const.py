import cadquery as cq

# Dimensions
length = 0.0625  # short side
width = 0.75    # long side
height = 0.0034 # thickness

# Create first rectangle (floor)
rect1 = cq.Workplane('XY').box(length, width, height)

# Create second rectangle (wall): stands upright, long edge meets the long edge of rect1
# We'll rotate it 90 deg about the X axis and position its bottom edge flush with the side of rect1
# The 'wall' rectangle's base will be coplanar with length x height face at (y = width/2)
rect2 = (
    cq.Workplane('XY')
    .box(length, width, height)
    .rotate((0,0,0), (1,0,0), 90)
    .translate((0, width/2 + height/2, height/2))
)

# rect1 is centered at (0,0,0). Its top face is at z=+height/2. 
# rect2 is rotated so its length runs along X, height along Y, width along Z.
# Translate rect2 so its 'bottom' (in Y) sits flush with rect1's top edge at y=+width/2.

# Combine
result = rect1.union(rect2)

# Export
result.val().exportStl("MCTS_with_Const.stl")