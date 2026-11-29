from cadquery import cq

# Step 1: Create a rectangular sketch with specified dimensions.
rect_sketch = cq.Sketch()
rect_sketch.rect(0.75, 0.664347)

# Step 2: Define the shorter sides of the rectangle as roughly half the size of the longer sides.
# This step is not necessary for the CAD model as we already have the dimensions.

# Step 3: Sketch a right trapezoid with given height and bases.
trap_sketch = cq.Sketch()
trap_sketch.segment((0, 0), (0.280836, 0))
trap_sketch.segment((0.280836, 0), (0.562673, 0.374227))
trap_sketch.segment((0.562673, 0.374227), (0, 0.374227))
trap_sketch.segment((0, 0.374227), (0, 0))

# Step 4: Attach the longer base of the trapezoid to one end of the rectangle.
# We will position the trapezoid sketch in relation to the rectangle sketch in the next step.

# Step 5: Extrude the combined sketch to form a tiered, rectangular object.
result = (cq.Workplane("XY")
           .placeSketch(rect_sketch)
           .extrude(0.664347)
           .faces("<Z").workplane()
           .placeSketch(trap_sketch)
           .translate((0.75 - 0.562673, 0))
           .extrude(0.374227))

# Export the result as an STL file.
result.val().exportStl("Const.stl")