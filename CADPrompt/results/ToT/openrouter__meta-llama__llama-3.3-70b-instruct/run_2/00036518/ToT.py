# Import necessary libraries
from cadquery import cq

# Create a new CadQuery assembly
def create_sliced_cylinder():
    # Create a cylinder with a diameter of 0.375 units and a height of 0.691189 units
    cylinder = cq.Workplane("XY").circle(0.375 / 2).extrude(0.691189)

    # Define the points for the cutting plane
    p1 = (0, -0.375 / 2, 0)
    p2 = (0.208765, -0.375 / 2, 0.691189)
    p3 = (0, 0.375 / 2, 0)

    # Create the cutting plane
    cut_plane = cq.Workplane("XY").moveTo(p1[0], p1[1]).lineTo(p2[0], p2[1]).lineTo(p3[0], p3[1]).close().extrude(-0.1)

    # Cut the cylinder with the cutting plane
    sliced_cylinder = cylinder.cut(cut_plane)

    # Rotate and adjust the final object for proper orientation and positioning
    final_object = sliced_cylinder.rotate((0, 0, 0), (0, 0, 1), 0).translate((0, 0, 0))

    # Save the output as an STL file
    final_object.val().exportStl("ToT.stl")

# Call the function to create and export the sliced cylinder
create_sliced_cylinder()