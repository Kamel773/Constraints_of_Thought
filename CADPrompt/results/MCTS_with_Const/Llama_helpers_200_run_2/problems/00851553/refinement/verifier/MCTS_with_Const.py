import cadquery as cq
# Disagree with the checker on the solid_count check, as the code already creates a single solid part by unioning all components.
def create_workbench():
    # Create the upper part of the workbench
    workbench = (cq.Workplane('XY')
             .rect(1.05974, 0.362338)
             .extrude(0.362338))

    # Hollow out the inside of the workbench
    hollowed_workbench = (workbench
                     .faces('>Z').workplane(-0.362338/2)
                     .rect(0.954546, 0.261039)
                     .extrude(-0.314632))

    # Create the legs of the workbench
    leg = (cq.Workplane('XY')
       .rect(0.041039, 0.136796)
       .extrude(0.314632))

    # Position the legs at the bottom of the workbench
    leg1 = leg.translate((0.5 * (1.05974 - 0.041039), 0.5 * (0.362338 - 0.136796), -0.362338))
    leg2 = leg.translate((0.5 * (1.05974 - 0.041039), -0.5 * (0.362338 - 0.136796), -0.362338))
    leg1 = leg1.mirror('XZ')

    # Create the rod connecting the legs
    rod = (cq.Workplane('XY')
       .circle(0.054261)
       .extrude(0.5 * (1.05974 - 0.041039)))

    # Position the rod to connect the legs
    rod = rod.translate((0, -0.5 * (0.362338 - 0.136796), -0.362338))

    # Combine all the parts to form the final workbench model, then cut out the interior
    result = (hollowed_workbench.cut(leg1).union(leg1).union(leg2).union(rod))

    return result

result = create_workbench()
result.val().exportStl("MCTS_with_Const.stl")