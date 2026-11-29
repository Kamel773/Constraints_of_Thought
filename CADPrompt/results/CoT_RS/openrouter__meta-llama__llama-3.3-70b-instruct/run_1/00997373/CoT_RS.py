
from cadquery import cq

# Create a new CadQuery assembly
result = (
    cq.Workplane("XY")
    # Create the base rectangular object
    .rect(1.5, 0.016304)
    .extrude(1.22283)
    # Create the first cylindrical hole
    .faces("+Z")
    .workplane()
    .moveTo(0.433378, 0)
    .circle(0.0652175)
    .cutThruAll()
    # Create the second cylindrical hole
    .faces("+Z")
    .workplane()
    .moveTo(0.433378 + 0.195652, 0)
    .circle(0.0652175)
    .cutThruAll()
    # Create the third cylindrical hole
    .faces("+Z")
    .workplane()
    .moveTo(0.433378 + 0.195652 * 2, 0)
    .circle(0.0652175)
    .cutThruAll()
)
# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")
   