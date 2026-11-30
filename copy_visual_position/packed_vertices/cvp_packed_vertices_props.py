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


import bmesh
import bpy

from .. import cvp_clipboard

class SaveCopyVertLoc(bpy.types.PropertyGroup):
    id: bpy.props.IntProperty(name="Index")
    location: bpy.props.FloatVectorProperty(name="location")


class CVP_OT_CopyVisualVertsPosButton(bpy.types.Operator):
    bl_label = "Copy vertex"
    bl_idname = "object.copy_pack_visual_vertex"
    bl_description = "Contpy the visual position from selected mesh vertex"

    def execute(self, context):
        scene = bpy.context.scene
        PosList = []
        obj = bpy.context.edit_object
        me = obj.data
        bm = bmesh.from_edit_mesh(me)
        for vert in bm.verts:
            if vert.select:
                # v.co.x = 0
                ref = vert.index
                PosList.append((ref, vert.co))
        if scene.cvp_use_clipboard:
            try:
                cvp_clipboard.write(context.window_manager, "vertices", PosList)
            except ValueError as exc:
                self.report({'ERROR'}, str(exc))
                return {'CANCELLED'}
            return {'FINISHED'}

        scene.CopiedVertex.clear()
        for pos in PosList:
            id = pos[0]
            prop = scene.CopiedVertex.add()
            prop.id = id
            prop.location = pos[1]
        return {'FINISHED'}

class CVP_OT_PasteVisualVertsPosButton(bpy.types.Operator):
    bl_label = "Paste vertex"
    bl_idname = "object.paste_pack_visual_vertex"
    bl_description = "Paste the visual position to selected mesh vertex"
    bl_options = {'UNDO'}

    def execute(self, context):
        scene = bpy.context.scene
        if scene.cvp_use_clipboard:
            try:
                PosList = cvp_clipboard.read(context.window_manager, "vertices")
            except ValueError as exc:
                self.report({'ERROR'}, str(exc))
                return {'CANCELLED'}
        else:
            PosList = [(cb.id, cb.location) for cb in scene.CopiedVertex]
        obj = bpy.context.edit_object
        me = obj.data
        bm = bmesh.from_edit_mesh(me)

        for vertex_id, location in PosList:
            for vert in bm.verts:
                if vert.select:
                    if vert.index == vertex_id:
                        vert.co = location
        bmesh.update_edit_mesh(me)
        me.update()
        return {'FINISHED'}

# -------------------------------------------------------------------
#   Register & Unregister
# -------------------------------------------------------------------

classes = (
    SaveCopyVertLoc,
    CVP_OT_CopyVisualVertsPosButton,
    CVP_OT_PasteVisualVertsPosButton,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)

    bpy.types.Scene.CopiedVertex = bpy.props.CollectionProperty(type=SaveCopyVertLoc)


def unregister():
    del bpy.types.Scene.CopiedVertex

    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)