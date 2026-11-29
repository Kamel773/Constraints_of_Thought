from cadquery import cq

def create_mountain_profile():
    # Define the parameters
    total_length = 0.676776
    peak1 = 0.102138
    trough1 = 0.059507
    peak2 = 0.135891
    trough2 = 0.05773
    peak3 = 0.089704
    base_width = 0.20312
    extrude_height = 0.75
    translate_x = -0.349931

    # Create the profile
    profile = (
        cq.Workplane("XY")
        .moveTo(0, 0)
        .lineTo(total_length * (peak1 - trough1) / (2 * (peak1 - trough1 + peak2 - trough2)), peak1)
        .lineTo(total_length / 2, trough1)
        .lineTo(total_length / 2, peak2)
        .lineTo(total_length * (1 + (peak3 - trough2) / (2 * (peak1 - trough1 + peak2 - trough2))), trough2)
        .lineTo(total_length, peak3)
        .lineTo(total_length, 0)
        .lineTo(0, 0)
        .close()
    )

    # Extrude the profile
    mountain = profile.extrude(extrude_height)

    # Translate the object
    mountain = mountain.translate((translate_x, 0, 0))

    return mountain

# Create and export the mountain model
mountain_model = create_mountain_profile()
result = mountain_model.val().exportStl("ToT.stl")