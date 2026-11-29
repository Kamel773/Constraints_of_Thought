import cadquery as cq

length = 0.051687
width = 0.120604
extrude_height = 0.75
trap_height = 0.035
trap_top = 0.025

# Calculate y positions for trapezium base and top
trapezium_base_y = width / 2
trapezium_top_y = width / 2 + trap_height

# Corrected points: ensure continuity and no zero-length edges
pts = [
    (-length/2, -width/2),   # Bottom left corner
    (length/2, -width/2),    # Bottom right corner
    (length/2, trapezium_base_y),
    (trap_top/2, trapezium_top_y),
    (-trap_top/2, trapezium_top_y),
    (-length/2, trapezium_base_y),
    (-length/2, -width/2)    # Closing the loop explicitly
]

result = cq.Workplane('XY').polyline(pts).close().extrude(extrude_height)
result.val().exportStl('CoV.stl')