# 2022-sessional-2

2) Odoo provides security mechanisms to grant or restrict access to data. Considering the security on "sale order" model, answer the following questions.  
(4 + 4 + 4 + 4 = 16 Marks)

```xml
<record id="group_officer_id" model="res.groups">
    <field name="name">Officer</field>
</record>

<record id="group_manager_id" model="res.groups">
    <field name="name">Manager</field>
    <field name="implied_ids" eval="[(4, ref('group_officer_id'))]"/>
</record>

<record id="record_rule_id_1" model="ir.rule">
    <field name="name">Record Rule1</field>
    <field name="model_id" ref="model_sale_order"/>
    <field name="domain_force">[('user_id','!=',user.id)]</field>
    <field name="groups" eval="[(4, ref('sale.group_officer_id'))]"/>
    <field name="perm_read" eval="False"/>
    <field name="perm_write" eval="False"/>
</record>

<record id="record_rule_id_2" model="ir.rule">
    <field name="name">Record Rule1</field>
    <field name="model_id" ref="model_sale_order"/>
    <field name="domain_force">[('state','=','draft')]</field>
    <field name="groups" eval="[(4, ref('sale.group_manager_id'))]"/>
    <field name="perm_create" eval="False"/>
    <field name="perm_write" eval="False"/>
    <field name="perm_unlink" eval="False"/>
</record>
```

```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_1,sale.order,model_sale_order,sale.group_officer_id,1,1,1,0
access_2,sale.order,model_sale_order,sale.group_manager_id,0,0,0,1
access_3,sale.order,model_sale_order,,0,0,0,0
```

1) When and which operations (CRUD) can be performed by a user with role group_officer on a sale order object? Justify your answer.

2) When and which operations (CRUD) can be performed by a user with role group_manager on a sale order object? Justify your answer.

3) Explain access rights. Can users perform operations on an object for which access rights are not defined?

4) Explain record rules. Can users perform operation on an object for which record rules are not defined?
