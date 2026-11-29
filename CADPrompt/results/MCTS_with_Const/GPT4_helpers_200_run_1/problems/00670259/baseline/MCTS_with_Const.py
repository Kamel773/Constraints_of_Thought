import cadquery as cq
# Dimensions in meters
outer_length = 0.06
outer_width = 0.06
height = 0.75
wall_thickness = 0.0045
# Create the outer box
outer = cq.Workplane('XY').rect(outer_length, outer_width).extrude(height)
# Hollow the box to create the pipe (rectangular tube)
result = outer.faces('>Z').workplane().rect(outer_length - 2*wall_thickness, outer_width - 2*wall_thickness).cutThruAll()
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")