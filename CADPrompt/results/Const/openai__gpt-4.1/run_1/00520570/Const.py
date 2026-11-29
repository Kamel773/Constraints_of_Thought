import cadquery as cq

# Step 1: Define dimensions (in meters)
base_width = 0.767871      # bottom width of the trapezoid
top_width = 1.04978        # top width of the trapezoid
trapezoid_height = 0.576632 # height of the trapezoid
length = 0.012814          # extrusion length (thickness)

# Step 2: Sketch 2D isosceles trapezoid centered at origin in XY plane
# Calculate the half-widths
half_base = base_width / 2
half_top = top_width / 2
half_height = trapezoid_height / 2

# Define the four 2D points (from bottom-left, counter-clockwise):
p1 = (-half_base, -half_height)   # bottom left
p2 = (half_base, -half_height)    # bottom right
p3 = (half_top, half_height)      # top right
p4 = (-half_top, half_height)     # top left

# Construct 2D trapezoid profile
trapezoid_2d = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p4, p1])
    .close()
)

# Step 3: Extrude the 2D shape along Z to make 3D solid
trapezoid_3d = trapezoid_2d.extrude(length)

# Step 4: Center the solid about the global origin
# Since extrusion is along +Z by default, the object runs from z=0 to z=length
# Move the solid so that its center is at z=0 (i.e., shift by -length/2 in Z)
trapezoid_3d = trapezoid_3d.translate((0, 0, -length/2))

# Step 5: Apply rotation if required (for demonstration, rotate so length is along Y axis)
# For example, rotate 90 deg about X to put 'length' along Y, or adjust as needed
# Here, we keep default orientation unless otherwise specified
# (No rotation applied unless specified)

# Step 6: Apply translation if specified (none specified, so skip)

# Export the solid as STL
trapezoid_3d.val().exportStl("Const.stl")