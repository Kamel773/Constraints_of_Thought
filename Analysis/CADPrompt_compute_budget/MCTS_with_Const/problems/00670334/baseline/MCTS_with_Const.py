import cadquery as cq
# Create a rectangular prism of 0.75 x 0.4 x 0.2375 units
result = cq.Workplane('XY').rect(0.75, 0.4).extrude(0.2375)
# Cut a centered hole of diameter 0.11875 units through the solid
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').hole(0.11875)
result.val().exportStl("MCTS_with_Const.stl")