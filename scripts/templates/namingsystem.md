---
topic: namingsystem-{{ig-var: id }}
subject: {{ig-var: reference }}
expand: yes
---

## {{page-title}}

<fql>
	from NamingSystem
	where id = '{{ig-var: id }}'
	select Name: name, Status: status, Kind: kind, Description: description
</fql>

<fql>
	from NamingSystem
	where id = '{{ig-var: id }}'
	select join uniqueId { Type: type, Identifier: value, Preferred: preferred }
</fql>

{{page:Resource-View-Example}}
