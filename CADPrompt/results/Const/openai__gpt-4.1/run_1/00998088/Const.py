import cadquery as cq

# Step 1: Define plate dimensions
plate_length = 1.5
plate_width = 0.413793
plate_height = 0.031034

# Step 3: Calculate cutout dimensions
cutout_length = (plate_length - 1.28276) / 2  # = 0.10862
cutout_width = plate_width - 0.31034          # = 0.103453
fillet_radius = 0.025

# Step 1 & 2: Create the main plate
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Step 4: Position of first cutout (left end)
# Centered along width, placed flush with left edge (long edge)
cutout1_center_x = -(plate_length / 2) + (cutout_length / 2)
cutout1_center_y = 0  # centered along width

# Create 2D cutout profile with fillets on left corners (long edge)
def cutout_profile():
    # Rectangle corners: bottom left, bottom right, top right, top left
    pts = [
        (-cutout_length / 2, -cutout_width / 2),   # 0: bottom left (on long edge)
        ( cutout_length / 2, -cutout_width / 2),   # 1: bottom right (on long edge)
        ( cutout_length / 2,  cutout_width / 2),   # 2: top right
        (-cutout_length / 2,  cutout_width / 2),   # 3: top left
    ]
    # Draw polyline and close, polyline already closed by including pts[0] last
    wp = cq.Workplane("XY").polyline([
        pts[0], pts[1], pts[2], pts[3], pts[0]
    ])
    # Convert to face (updated: remove bad .add(tag=...) call)
    face = wp.close().consolidateWires().toPending().faces().workplane()
    # Select vertices with min X (the left edge) and fillet
    fillet_wp = face.vertices("<X").fillet(fillet_radius)
    return fillet_wp

# Step 5: First cutout
cutout1 = (
    cq.Workplane("XY")
    .center(cutout1_center_x, cutout1_center_y)
    .placeSketch(
        cutout_profile()
    )
    .extrude(-plate_height)
)

# Step 6: Mirror the cutout to the right side
cutout2_center_x = (plate_length / 2) - (cutout_length / 2)
cutout2 = (
    cq.Workplane("XY")
    .center(cutout2_center_x, cutout1_center_y)
    .placeSketch(
        cutout_profile()
    )
    .extrude(-plate_height)
)

# Step 7: Cut the cutouts from the plate
result = plate.cut(cutout1).cut(cutout2)

# Export
result.val().exportStl("Const.stl")