import cadquery as cq
# Define the dimensions of the rectangular prism
length = 1.5
width = 1.02857
height = 0.17143
# Define the dimensions and positioning of the holes
diameter = 0.095635
inset_length = 0.263507
inset_width = 0.219429
# Create the base solid
result = (cq.Workplane('XY').box(length, width, height))
# Create the holes
holes = (
    cq.Workplane('XY').circle(diameter/2).extrude(height)
   .translate([(inset_length), (inset_width), 0])
   .union(
        cq.Workplane('XY').circle(diameter/2).extrude(height)
       .translate([(length - inset_length), (inset_width), 0])
    )
   .union(
        cq.Workplane('XY').circle(diameter/2).extrude(height)
       .translate([(inset_length), (width - inset_width), 0])
    )
   .union(
        cq.Workplane('XY').circle(diameter/2).extrude(height)
       .translate([(length - inset_length), (width - inset_width), 0])
    )
)
# Subtract the holes from the base solid
result = result.cut(holes)
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")