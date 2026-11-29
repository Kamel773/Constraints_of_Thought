from cadquery import cq

cq = cq
# Create a new CAD query object
result = (cq.Workplane("XY")
           # Create the main square
        .rect(1.1056, 1.22951)
           # Add two small rectangles on the left and right edges
        .faces("<Z")
        .rect(1.76342, 0.368852, center=True)
        .extrude(0.368852 * 2)
           # Create a workplane at the top of the rectangles
        .workplane(offset=0.368852 * 2)
        .rect(1.1056, 1.22951)
           # Close the sketch by adding edges to connect the rectangles
        .faces("<Z")
        .fillet(0.1)
           # Extrude the entire sketch to a depth of 0.122951 units
        .workplane(offset=-0.122951)
        .split(keepTop=True))
result = result.val()
result.exportStl("ToT.stl")