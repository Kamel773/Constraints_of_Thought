import cadquery as cq

# Define main square dimensions
overall_length = 1.5
overall_width = 1.5
extrude_height = 0.023438
margin = 0.05625

# Calculate dimensions for the smaller square
top_length = overall_length - 2 * margin
top_width = overall_width - 2 * margin

# Create the base square and extrude
base = (
    cq.Workplane("XY")
    .rect(overall_length, overall_width)
    .extrude(extrude_height)
)

# Create the top square, slightly smaller, and extrude it on top of the base
smaller_square = (
    cq.Workplane("XY")
    .rect(top_length, top_width)
    .extrude(extrude_height)
    .translate((0, 0, extrude_height))  # move on top of the base
)

# Combine the two solids
final_obj = base.union(smaller_square)

# Export as STL
final_obj.val().exportStl("CoT_RS.stl")
