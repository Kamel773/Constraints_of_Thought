import cadquery as cq

# Parameters
height1 = 0.242143           # Height of first (lower) section
height2 = 0.321568           # Height of second (upper) section
hole_diam1 = 0.332143        # Small hole diameter (lower half)
hole_diam2 = 0.728571        # Large hole diameter (upper half)
outer_diam = 1.0             # Example outer diameter (adjust as needed)

# Step 1: Create first half (smaller hole)
pipe1 = (
    cq.Workplane("XY")
    .circle(outer_diam / 2)
    .circle(hole_diam1 / 2)
    .extrude(height1)
)

# Step 2: At the top, create second half with larger hole
# Correct: use .wires().toList() on a Workplane object
profile2 = cq.Workplane("XY").circle(outer_diam / 2).circle(hole_diam2 / 2).wires().toList()

pipe2 = (
    pipe1
    .faces("+Z")
    .workplane()
    .center(0, 0)
    .placeSketch(*profile2)
    .extrude(height2)
)

# Export the result as STL
pipe2.val().exportStl("CoT.stl")
