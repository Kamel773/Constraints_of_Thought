from cadquery import cq

def create_cylinders():
    # Create the first cylinder
    cylinder1 = (cq.Workplane("XY")
                    .circle(0.38527 / 2)
                    .extrude(0.256849)
                    )

    # Create the second cylinder connected to the center of the first cylinder's base
    cylinder2 = (cq.Workplane("XY")
                    .circle(0.256849 / 2)
                    .extrude(0.493151)
                    )

    # Combine the two cylinders
    result = cylinder1.union(cylinder2)

    # Export the result as an STL file
    result.val().exportStl("ToT.stl")

# Call the function to create and export the cylinders
create_cylinders()