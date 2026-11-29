from cadquery import cq

column_length = 0.05  # meters

column_width = 0.35  # meters

horizontal_length = 1.175  # meters
horizontal_width = 0.30  # meters

# Sketch a block 'U'-shaped object with the given dimensions
_columns = (cq.Workplane("XY")
              .rect(column_length, column_width)
              .extrude(0.725)  # leg_height
             )

_surface = (cq.Workplane("XY")
             .rect(horizontal_length, horizontal_width)
             .extrude(0.025)  # surface_height
            )

# Combine the extruded columns and horizontal section to form the inverted table
_table = (_columns
         .translate([-(column_length/2) + (horizontal_length/2 - column_length), 0, 0])
         .union(_surface)
        )

# Create a second column and combine it with the first one and the surface
_second_column = (_columns
                 .translate([(horizontal_length - column_length)/2 + column_length/2, 0, 0])
                )

_table = (_table
         .union(_second_column)
        )

_table = _table.val()
_table.exportStl("Const.stl")