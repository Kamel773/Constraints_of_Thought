import cadquery as cq
# Dimensions
length = 0.475652
width_base = 0.049547
width_top = 0.198188
height = 0.317101
# Create base rectangle and extrude
result = cq.Workplane("XY").rect(length, width_base, centered=True).extrude(height)
# Create top rectangle, centered, and extrude on top of base
result = result.faces("+Z").workplane(centerOption='CenterOfMass').rect(length, width_top, centered=True).extrude(height)
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")