import cadquery as cq

# Parameters
outer_diameter = 1.0  # Assumed outer diameter, as not specified
height1 = 0.242143
hole_diameter1 = 0.332143
height2 = 0.321568
hole_diameter2 = 0.728571

# First half: pipe segment with small hole
def pipe_section(od, id, h):
    return (
        cq.Workplane("XY")
        .circle(od / 2)
        .circle(id / 2)
        .extrude(h)
    )

pipe1 = pipe_section(outer_diameter, hole_diameter1, height1)

# Second half: pipe segment with larger hole
pipe2 = (
    cq.Workplane("XY")
    .workplane(offset=height1)
    .circle(outer_diameter / 2)
    .circle(hole_diameter2 / 2)
    .extrude(height2)
)

# Combine both segments
result = pipe1.union(pipe2)

result.val().exportStl("MCTS_with_CoT.stl")