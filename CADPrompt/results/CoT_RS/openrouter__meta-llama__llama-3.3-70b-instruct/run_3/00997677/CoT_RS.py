from cadquery import cq

# Create the base rectangle
base = cq.Workplane("XY").rect(1.5, 0.75).extrude(0.034954)

# Create the smaller rectangles for the columns
column = cq.Workplane("XY").rect(0.35911, 0.581568).extrude(0.699153)

# Place the columns symmetrically at each end of the base rectangle
assembly = (base
           .faces("<Z").workplane().center(0.5 - 0.055864 - 0.35911/2, 0).moveTo(0, 0).union(column)
           .faces("<Z").workplane().center(0.5 - 0.055864 - 0.35911/2, 0).moveTo(0, 0).union(column)
           .faces("<Z").workplane().center(-0.5 + 0.055864 + 0.35911/2, 0).moveTo(0, 0).union(column)
           .faces("<Z").workplane().center(-0.5 + 0.055864 + 0.35911/2, 0).moveTo(0, 0).union(column)
           )

# Translate the entire assembly so that the base of the columns aligns with the bottom of the base rectangle
result = assembly.translate((0, 0, -0.699153 + 0.034954))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")