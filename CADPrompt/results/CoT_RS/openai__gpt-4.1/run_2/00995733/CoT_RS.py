import cadquery as cq

# Parameters
d_horizontal = 0.024896  # length of horizontal section
d_vertical_spline = 0.752339  # length of curved (vertical) section
extrude_depth = 0.018672
thickness = 0.025  # thickness of the L shape arms

# Start a 2D sketch
result = (
    cq.Workplane('XY')
    # Start at origin
    .moveTo(0, 0)
    # Draw horizontal section
    .lineTo(d_horizontal, 0)
    # Draw a spline curve upwards and slightly to the left (for the vertical leg)
    .spline([
        (d_horizontal, 0),
        (d_horizontal - thickness * 0.5, d_vertical_spline * 0.35),
        (d_horizontal - thickness, d_vertical_spline)
    ])
    # Draw vertical straight segment up (vertical arm)
    .lineTo(d_horizontal - thickness, d_vertical_spline + 0.25)
    # Draw thickness to the left
    .lineTo(d_horizontal - thickness - thickness, d_vertical_spline + 0.25)
    # Down along vertical arm
    .lineTo(d_horizontal - thickness - thickness, d_vertical_spline)
    # Spline back down (mirror of upward spline)
    .spline([
        (d_horizontal - thickness - thickness, d_vertical_spline),
        (d_horizontal - thickness * 1.5, d_vertical_spline * 0.35),
        (0, 0)
    ])
    .close()
    # Extrude to thickness
    .extrude(extrude_depth)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")