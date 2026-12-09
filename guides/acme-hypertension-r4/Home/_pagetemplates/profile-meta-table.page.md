---
topic: profile-meta-table
---
<!-- resource-meta-table plus the Parent row, for StructureDefinitions.
     The values are page header variables that scripts/build_ig.py writes. -->
<table class="table meta-table">
  <tr>
    <td colspan="3">
      <i>Official URL:</i> <code>{{variable:canonical}}</code>
    </td>
  </tr>
  <tr>
    <td colspan="3">
      <i>Parent:</i> {{variable:parent}}
    </td>
  </tr>
  <tr>
    <td>
      <i>Version:</i> {{variable:guide-version}}
    </td>
    <td>
      <i>Status:</i> {{variable:resource-status}}
    </td>
    <td>
      <i>Computable name:</i> {{variable:computable-name}}
    </td>
  </tr>
</table>
