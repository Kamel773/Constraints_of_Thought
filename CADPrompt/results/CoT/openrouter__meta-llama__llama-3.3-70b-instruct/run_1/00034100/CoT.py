from cadquery import cq

# Create a rectangular block
result = (cq.Workplane("XY").rect(0.47368, 0.31579).extrude(0.75))

# Position a cylinder above the midpoint of the rectangle and negatively extrude it through the block to create a circular hole
result = (result.faces("+Z").workplane(-0.146132).circle(0.098103).cutThruAll())

# Create a thin slit with a width of 0.007895 units extending from the top of the circular hole to the shorter edge of the rectangle
slit = (cq.Workplane("XY").rect(0.007895, 0.31579).extrude(-0.196132 + 0.146132 + 0.098103 * 2))

# Translate the slit to the desired position
result = (result.faces("+Z").workplane(-0.146132 + 0.098103).center((0.47368/2 - 0.098103 - 0.007895/2), 0).cut(slit))

# Save the output as an STL file
result.val().exportStl("CoT.stl")