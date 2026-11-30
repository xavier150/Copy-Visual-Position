# SPDX-FileCopyrightText: 2024 Xavier Loux
# SPDX-FileCopyrightText: 2013 Blender Foundation
#
# SPDX-License-Identifier: GPL-3.0-or-later

# ====================== BEGIN GPL LICENSE BLOCK ============================
#
#  This program is free software: you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with this program.  If not, see <http://www.gnu.org/licenses/>.
#  All rights reserved.
#
# ======================= END GPL LICENSE BLOCK =============================

# ----------------------------------------------
#  with this Addons you will be able to easily copy and paste the visual position of an object in your scene, this works also for Vertices in EditMode and also the chains of Bones in PoseMode
#  xavierloux.com
# ----------------------------------------------

import importlib
import traceback

import bpy

_was_registered = globals().get("_is_registered", False)
if _was_registered:
    globals()["unregister"]()

try:
    from . import cvp_clipboard
    from . import cvp_utils
    from . import cvp_props
    from . import cvp_ui
    from . import packed_bones
    from . import packed_objs
    from . import packed_vertices
    from . import single_object
    from . import cvp_panels

    if "cvp_clipboard" in locals():
        importlib.reload(cvp_clipboard)
    if "cvp_utils" in locals():
        importlib.reload(cvp_utils)
    if "cvp_props" in locals():
        importlib.reload(cvp_props)
    if "cvp_ui" in locals():
        importlib.reload(cvp_ui)
    if "packed_bones" in locals():
        importlib.reload(packed_bones)
    if "packed_objs" in locals():
        importlib.reload(packed_objs)
    if "packed_vertices" in locals():
        importlib.reload(packed_vertices)
    if "single_object" in locals():
        importlib.reload(single_object)
    if "cvp_panels" in locals():
        importlib.reload(cvp_panels)
except Exception:
    print("Failed to import addon modules:")
    traceback.print_exc()
    raise


bl_info = {}


# -------------------------------------------------------------------
#   Register & Unregister
# -------------------------------------------------------------------

classes = (
)
_is_registered = False

def register():
    global _is_registered
    try:
        for cls in classes:
            bpy.utils.register_class(cls)

        cvp_props.register()
        cvp_ui.register()
        packed_bones.register()
        packed_objs.register()
        packed_vertices.register()
        single_object.register()
        cvp_panels.register()
        _is_registered = True
    except Exception:
        print("Failed to register addon:")
        traceback.print_exc()
        raise

def unregister():
    global _is_registered
    try:
        cvp_panels.unregister()
        single_object.unregister()
        packed_vertices.unregister()
        packed_objs.unregister()
        packed_bones.unregister()
        cvp_ui.unregister()
        cvp_props.unregister()

        for cls in reversed(classes):
            bpy.utils.unregister_class(cls)
        _is_registered = False
    except Exception:
        print("Failed to unregister addon:")
        traceback.print_exc()
        raise


if _was_registered:
    register()
