import cadquery as cq

# Parameters
ground_len = 0.307377  # X (length)
ground_wid = 0.307377  # Z (width)
ground_thick = 0.012295  # Y (height)
rect_wid = 0.184426  # Z (width of upper rectangle)
rect_len = 0.307377  # X (length of upper rectangle)
rect_height = 0.737705  # Y (height of upper body)

# Create base square on XZ plane
doc = (
    cq.Workplane("XZ")
    .center(0, 0)
    .rect(ground_len, ground_wid)
    .extrude(ground_thick)
)

# Create pillar body, centered, starting from top face of base
doc = (
    doc
    .faces("+Y")
    .workplane()
    .center(0, 0)
    .rect(rect_len, rect_wid)
    .extrude(rect_height)
)

# Export as STL
doc.val().exportStl("CoT.stl")