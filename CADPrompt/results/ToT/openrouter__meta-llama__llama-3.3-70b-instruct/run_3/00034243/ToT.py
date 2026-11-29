from cadquery import cq

cq = cq
# Create a workplane
workplane = cq.Workplane("XY").tag("base")

# Create the main cylinder
main_cylinder = workplane.cylinder(0.75, 0.1).tag("main_cylinder")

# Calculate the offset for the holes
offset = 0.75 / 2 - 0.0562 - 0.041187

# Create the four holes
holes = (
    main_cylinder
    .faces(">Z").workplane(-0.05)
    .move(0.7071*offset, 0.7071*offset)
    .circle(0.0562).extrude(-0.1)
    .union(
        main_cylinder
        .faces(">Z").workplane(-0.05)
        .move(-0.7071*offset, 0.7071*offset)
        .circle(0.0562).extrude(-0.1)
    )
    .union(
        main_cylinder
        .faces(">Z").workplane(-0.05)
        .move(0.7071*offset, -0.7071*offset)
        .circle(0.0562).extrude(-0.1)
    )
    .union(
        main_cylinder
        .faces(">Z").workplane(-0.05)
        .move(-0.7071*offset, -0.7071*offset)
        .circle(0.0562).extrude(-0.1)
    )
)

# Rotate the part by 45 degrees and then 90 degrees around Y-axis
result = (
    holes
    .rotate((0,0,0), (0,0,1), -45)
    .rotate((0,0,0), (0,1,0), 90)
    .translate((0,0,-0.05))
)

# Save the result to an STL file
result.val().exportStl("ToT.stl")