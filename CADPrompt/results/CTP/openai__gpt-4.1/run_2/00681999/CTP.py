import cadquery as cq

# First, create the main 2D rectangle and extrude it to form a solid
main = cq.Workplane('XY').rect(0.75, 0.5).extrude(0.25)

# Create the cut tool: a smaller rectangle, move it up, then extrude to overlap the main solid
cut_tool = cq.Workplane('XY').rect(0.25, 0.25).translate((0, 0.125, 0)).extrude(0.26)

# Perform the cut operation between the solids
result = main.cut(cut_tool)

# Export the result to STL
result.val().exportStl('CTP.stl')