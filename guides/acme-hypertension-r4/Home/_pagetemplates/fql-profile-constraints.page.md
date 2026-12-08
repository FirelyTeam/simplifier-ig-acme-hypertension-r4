---
topic: fql-profile-constraints
---
<fql>
    from StructureDefinition
    where url = %canonical
    select join differential.element.where(constraint.exists()) {
        Path: id,
        join constraint {
            Id: key,
            Grade: severity,
            Details: human,
            Expression: expression
            }
        }
</fql>
