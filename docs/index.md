---
hide:
  - navigation
  - toc
---

# Meeting rooms, without the paper trail

MRBS is a free, web-based application for booking meeting rooms and other
shared resources. This manual covers **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Install MRBS**

    ---

    Prepare PHP and a database, install the application, and complete the
    initial setup.

    [:octicons-arrow-right-24: Get started](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Use the calendar**

    ---

    Find a room, create bookings, and manage recurring meetings.

    [:octicons-arrow-right-24: User guide](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Run your installation**

    ---

    Configure areas, rooms, users, authentication, email, and booking policy.

    [:octicons-arrow-right-24: Administrator guide](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Operate safely**

    ---

    Plan upgrades, secure the deployment, troubleshoot problems, and maintain
    the database.

    [:octicons-arrow-right-24: Operations guide](operations/security.md)

</div>

## Choose your path

=== "New installation"

    1. Check the [requirements](getting-started/requirements.md).
    2. Follow the [installation guide](getting-started/installation.md).
    3. Complete the [first setup](getting-started/first-setup.md).

=== "Existing installation"

    1. Read the [upgrade guide](operations/upgrading.md).
    2. Back up both the database and configuration.
    3. Review the [1.12.2 release notes](reference/release-notes.md).

=== "Need to configure something"

    Start with the [configuration overview](admin-guide/configuration.md), then
    use the [configuration reference](reference/configuration.md) to locate the
    relevant setting.

!!! info "Release-specific documentation"

    This manual describes MRBS 1.12.2. Settings and behavior on the development
    branch or in older releases may differ.

## What MRBS provides

- Day, week, month, and year calendar views
- Flexible recurring bookings
- Conflict prevention and configurable booking policies
- MySQL and PostgreSQL support
- Multiple authentication backends and access levels
- Email notifications, reports, and calendar export
- Multiple languages and per-area configuration

MRBS is distributed under the GNU General Public License. Source code,
downloads, and issue tracking are available from the
[MRBS project on GitHub](https://github.com/meeting-room-booking-system/mrbs-code).
