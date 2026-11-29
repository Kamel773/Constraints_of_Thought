from cadquery import cq

# Create the base rectangle
base = cq.Workplane("XY").rect(1.5, 0.75).extrude(0.034954)

# Create the smaller rectangles for the columns
column1 = cq.Workplane("XY").rect(0.35911, 0.581568).extrude(0.699153)
column2 = column1

# Position the columns symmetrically at each end of the base rectangle
column1 = column1.translate((0.5 * (1.5 - 2 * 0.055864 - 0.35911), 0, 0))
column2 = column2.translate((-0.5 * (1.5 - 2 * 0.055864 - 0.35911), 0, 0))

# Combine the base and columns into a single assembly
assembly = base.union(column1).union(column2)

# Translate the entire assembly so that the base of the columns aligns with the bottom of the base rectangle
assembly = assembly.translate((0, 0, -0.034954))

# Save the output as an STL file
assembly.val().exportStl("CoT_RS.stl")