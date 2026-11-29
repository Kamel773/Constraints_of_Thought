import cadquery as cq

# Parameters
outer_diameter = 1.0  # Assumed outer diameter, since not specified
height1 = 0.242143
height2 = 0.321568
hole_dia1 = 0.332143
hole_dia2 = 0.728571

# First half: pipe with smaller hole
def pipe_section(outer_dia, inner_dia, height):
    return (
        cq.Workplane("XY")
        .circle(outer_dia / 2)
        .circle(inner_dia / 2)
        .extrude(height)
    )

# Create first section
pipe1 = pipe_section(outer_diameter, hole_dia1, height1)

# Second half: pipe with larger hole, same outer diameter, stacked on top
pipe2 = (
    cq.Workplane("XY")
    .workplane(offset=height1)
    .circle(outer_diameter / 2)
    .circle(hole_dia2 / 2)
    .extrude(height2)
)

# Combine both sections
result = pipe1.union(pipe2)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
