import cadquery as cq
result = (
    cq.Workplane('XY')
   .rect(0.083333, 0.083333).at((0, 0)) # base of U-shape
   .union(cq.Workplane('XY').rect(0.083333, 0.083333).at((0, 0.416667))) # left column
   .union(cq.Workplane('XY').rect(0.083333, 0.083333).at((0.083333, 0.416667))) # right column
   .extrude(0.475) # extrude to create 3D object
   .faces('>Z').circle(0.06875).cut() # create hole
)
result.val().exportStl("MCTS_with_Const.stl")