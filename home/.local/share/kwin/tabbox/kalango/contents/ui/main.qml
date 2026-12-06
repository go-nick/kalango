/*
    kalango's Alt+Tab switcher, based on KWin's Sidebar switcher (kdeplasma-addons).

    SPDX-FileCopyrightText: 2011 Martin Gräßlin <mgraesslin@kde.org>
    SPDX-FileCopyrightText: 2013 Marco Martin <mart@kde.org>
    SPDX-FileCopyrightText: 2016 Kai Uwe Broulik <kde@privat.broulik.de>

    SPDX-License-Identifier: GPL-2.0-or-later

    kalango changes: black translucent panel instead of the Plasma dialog background,
    neon outline on the selected window instead of Plasma's highlight, rounded
    thumbnails, palette colors for the titles, and a vertical carousel: the selected
    window stays in the middle and the others slide up and down, smaller and dimmed.
*/
import QtQuick
import QtQuick.Effects
import QtQuick.Layouts
import org.kde.plasma.core as PlasmaCore
import org.kde.kirigami as Kirigami
import org.kde.kwin as KWin

KWin.TabBoxSwitcher {
    id: tabBox

    // kalango palette
    readonly property color panelColor: Qt.rgba(0, 0, 0, 0.85)
    readonly property color neon: "#3DFF9A"
    readonly property color textColor: "#E6F1EC"
    readonly property color mutedColor: "#7A8C85"
    readonly property int radius: 8
    readonly property int gap: Kirigami.Units.largeSpacing

    readonly property real screenFactor: screenGeometry.width / screenGeometry.height

    // Every entry has the same height, worked out from the panel width alone, so the
    // carousel never depends on an entry that may be gone
    readonly property real panelWidth: screenGeometry.width * 0.15
    readonly property real entryMargin: Kirigami.Units.smallSpacing * 2
    readonly property real thumbHeight: Math.round((panelWidth - 2 * gap - 2 * entryMargin) / screenFactor)
    readonly property real itemHeight: thumbHeight + Kirigami.Units.smallSpacing + Kirigami.Units.iconSizes.smallMedium + 2 * entryMargin

    currentIndex: thumbnailListView.currentIndex

    PlasmaCore.Dialog {
        id: dialog
        location: Application.layoutDirection === Qt.RightToLeft ? PlasmaCore.Types.RightEdge : PlasmaCore.Types.LeftEdge
        backgroundHints: PlasmaCore.Dialog.NoBackground
        visible: tabBox.visible
        flags: Qt.ToolTip | Qt.X11BypassWindowManagerHint
        x: screenGeometry.x + (Application.layoutDirection === Qt.RightToLeft ? screenGeometry.width - width : 0)
        y: screenGeometry.y

        // Focus scopes all the way down to the list, so the keys KWin forwards
        // (the arrows) reach it, as in KDE's Sidebar
        mainItem: FocusScope {
            id: panel
            width: tabBox.panelWidth
            height: tabBox.screenGeometry.height
            focus: true

            Rectangle {
                anchors.fill: parent
                color: tabBox.panelColor
            }

            // Thin neon edge on the screen side away from the wall
            Rectangle {
                anchors {
                    top: parent.top
                    bottom: parent.bottom
                    right: Application.layoutDirection === Qt.RightToLeft ? undefined : parent.right
                    left: Application.layoutDirection === Qt.RightToLeft ? parent.left : undefined
                }
                width: 1
                color: Qt.rgba(0.24, 1, 0.6, 0.35)
            }

            FocusScope {
                id: dialogMainItem
                anchors.fill: parent
                anchors.margins: tabBox.gap
                clip: true
                focus: true

                LayoutMirroring.enabled: Application.layoutDirection === Qt.RightToLeft
                LayoutMirroring.childrenInherit: true

                ListView {
                    id: thumbnailListView
                    focus: true
                    model: tabBox.model
                    anchors.fill: parent
                    spacing: tabBox.gap
                    // No dragging with the mouse; the arrow keys still move the selection
                    // (they'd follow interactive otherwise)
                    interactive: false
                    keyNavigationEnabled: true
                    // Carousel: keep the selected window centred and slide the list
                    highlightRangeMode: ListView.StrictlyEnforceRange
                    // Fixed numbers, not bound to currentItem: when the window list
                    // changes, currentItem is torn down mid-update, and a range bound
                    // to it made KWin crash (QQuickListView::viewportMoved).
                    preferredHighlightBegin: (height - tabBox.itemHeight) / 2
                    preferredHighlightEnd: (height + tabBox.itemHeight) / 2
                    highlightMoveDuration: Kirigami.Units.longDuration
                    highlightResizeDuration: 0

                    Connections {
                        target: tabBox
                        function onCurrentIndexChanged() {
                            thumbnailListView.currentIndex = tabBox.currentIndex;
                        }
                    }

                    delegate: MouseArea {
                        id: delegate
                        readonly property bool selected: ListView.isCurrentItem
                        width: thumbnailListView.width
                        height: tabBox.itemHeight
                        focus: ListView.isCurrentItem
                        // Neighbours shrink and fade
                        scale: selected ? 1 : 0.85
                        opacity: selected ? 1 : 0.55
                        Behavior on scale { NumberAnimation { duration: Kirigami.Units.longDuration; easing.type: Easing.OutCubic } }
                        Behavior on opacity { NumberAnimation { duration: Kirigami.Units.longDuration } }

                        Accessible.name: model.caption
                        Accessible.role: Accessible.ListItem

                        onClicked: {
                            if (tabBox.noModifierGrab) {
                                tabBox.model.activate(index);
                            } else {
                                thumbnailListView.currentIndex = index;
                            }
                        }

                        ColumnLayout {
                            id: delegateColumn
                            anchors {
                                left: parent.left
                                top: parent.top
                                right: parent.right
                                margins: tabBox.entryMargin
                            }

                            spacing: Kirigami.Units.smallSpacing

                            Item {
                                Layout.fillWidth: true
                                implicitHeight: tabBox.thumbHeight

                                KWin.WindowThumbnail {
                                    anchors.fill: parent
                                    wId: windowId
                                    layer.enabled: true
                                    layer.effect: MultiEffect {
                                        maskEnabled: true
                                        maskSource: thumbnailMask
                                        maskThresholdMin: 0.5
                                        maskSpreadAtMin: 1.0
                                    }
                                }

                                Rectangle {
                                    id: thumbnailMask
                                    anchors.fill: parent
                                    radius: tabBox.radius
                                    visible: false
                                    layer.enabled: true
                                }
                            }

                            RowLayout {
                                spacing: Kirigami.Units.smallSpacing
                                Layout.fillWidth: true

                                Kirigami.Icon {
                                    Layout.preferredHeight: Kirigami.Units.iconSizes.smallMedium
                                    Layout.preferredWidth: Kirigami.Units.iconSizes.smallMedium
                                    source: model.icon
                                }

                                Text {
                                    Layout.fillWidth: true
                                    text: model.caption
                                    color: delegate.selected ? tabBox.textColor : tabBox.mutedColor
                                    font.weight: delegate.selected ? Font.DemiBold : Font.Normal
                                    elide: Text.ElideRight
                                    maximumLineCount: 1
                                    textFormat: Text.PlainText
                                }
                            }
                        }
                    }

                    // Neon outline around the selected window
                    highlight: Rectangle {
                        color: Qt.rgba(0.24, 1, 0.6, 0.08)
                        border.color: tabBox.neon
                        border.width: 2
                        radius: tabBox.radius + Kirigami.Units.smallSpacing
                    }

                    Kirigami.PlaceholderMessage {
                        anchors.centerIn: parent
                        width: parent.width - Kirigami.Units.largeSpacing * 2
                        icon.source: "edit-none"
                        text: i18ndc("kwin", "@info:placeholder no entries in the task switcher", "No open windows")
                        visible: thumbnailListView.count === 0
                    }
                }
            }
        }

        onSceneGraphError: () => {
            // This slot is intentionally left blank, otherwise QtQuick may post a qFatal() message on a graphics reset.
        }
    }
}
