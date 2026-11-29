import cadquery as cq

# Step 1: Define parameters
height = 0.00656
outer_diameter = 1.5
wall_thickness = 0.203459

# Step 2: Calculate inner diameter
inner_diameter = outer_diameter - 2 * wall_thickness

# Step 3: Create the 2D ring profile in the YZ plane (since we will extrude along X)
sketch = (
    cq.Workplane("YZ")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .consolidateWires()
)

# Step 4 & 5: Extrude along x-axis (the ring's axis is along X)
# cadquery's extrude does NOT accept an 'axis' argument. To extrude along X, create sketch in YZ plane.
ring = sketch.extrude(height, both=False)

# Step 6: Center the ring along the x-axis so its center coincides with x=height/2
ring = ring.translate((height / 2, 0, 0))

# Export to STL
ring.val().exportStl("Const.stl")