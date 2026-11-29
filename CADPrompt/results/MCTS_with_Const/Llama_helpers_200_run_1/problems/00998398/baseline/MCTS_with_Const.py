import cadquery as cq
# Define the parameters
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
_top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
top_height = _top_height
# Create a sketch of an irregular pentagon with vertices at specified coordinates
pentagon = (cq.Workplane("XY")
               .moveTo(0, top_height)
               .lineTo(-mid_length/2 + mid_shift, 0)
               .lineTo(-bottom_length/2 + bottom_shift, -bottom_height)
               .lineTo(bottom_length/2 + bottom_shift, -bottom_height)
               .lineTo(mid_length/2 + mid_shift, 0)
               .close())
# Extrude the pentagon by a length of 0.75 to form a 3D pentagonal prism
result = pentagon.extrude(extrude_length)
# Export the final solid using STL format
result.val().exportStl("MCTS_with_Const.stl")