import cadquery as cq

# Step 1: Define parameters
outer_diameter = 1.5
height = 0.00656

# Step 2: Calculate the inner diameter
inner_diameter = outer_diameter - 2 * 0.203459

# Step 3: Create the ring profile in the YZ plane (for extrusion along X)
sketch = (
    cq.Sketch()
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2, mode='s')
)

# Step 4: Extrude along X-axis by 'height' (remove 'dir', use 'extrude' with 'both' or default direction, then rotate)
ring = (
    cq.Workplane('YZ')
    .placeSketch(sketch)
    .extrude(height)
    .rotate((0,0,0), (0,1,0), 90)  # Rotate so extrusion is along X
)

# Step 5: Move the ring so that its center aligns with x = 0.5 * height
dx = 0.5 * height
ring = ring.translate((dx, 0, 0))

# Export the result
ring.val().exportStl("Const.stl")