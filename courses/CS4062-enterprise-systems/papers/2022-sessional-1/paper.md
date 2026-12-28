# 2022-sessional-1

Q 3. Odoo Manifest file contains a single python dictionary, where each key specifies module metadata. Given a `__manifest__.py` file below, explain the purpose of all the components/ elements of the dictionary.

(Marks)

```python
__manifest__.py
{
    'name': 'Campus',
    'version': '15.0.1.0.0',
    'author': 'Ali',
    'website': 'http://www.nuces.edu.pk',
    'category': 'Campus Management System',
    'license': "AGPL-3",
    'Summary': 'A Module for Campus Management System',
    'depends': ['base'],
    'data': ['security/campus_security.xml',
             'security/ir.model.access.csv',
             'views/cms_student_view.xml'],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
```

Q 4. Given a structure of a simple Odoo project. Explain the purpose of all the directories of this project.

(05 Marks)

```
custom_addons
└── cms_student
    ├── data
    ├── demo
    ├── models
    ├── security
    ├── static
    ├── views
    ├── wizard
    ├── __init__.py
    └── __manifest__.py
```

<!-- page 2 -->

Q 5. Given Odoo Python class and the XML view of the class, explain every line along with the attributes used. (10 Marks)

```python
class CMSStudent(models.Model):
    _name = 'cms.student'
    _description = 'Student Information'

    name = fields.Char('Student Name', required=True)
    father_name = fields.Char('Father Name', required=True)
    contact_phone = fields.Char('Phone no.', default="+92")
    admission_date = fields.Date('Admission Date', default=date.today(), readonly=True)
    gender = fields.Selection([('male', 'Male'), ('female', 'Female')], 'Gender',
                              states={'done': [('readonly', True)]}, required=True)
    state = fields.Selection([('draft', 'Draft'), ('done', 'Done'), ('cancelled', 'Cancelled')],
                             'State', readonly=True, default="draft")
```

```xml
<!-- Form View Of Student's Profiles -->
<record id="view_cms_student_form_id" model="ir.ui.view">
    <field name="name">cms.student.form</field>
    <field name="model">cms.student</field>
    <field name="arch" type="xml">
        <form string="Student Information">
            <sheet>
                <div>
                    <group colspan="4" col="4" string="Student Information">
                        <field name="name" attrs="{'readonly': [('state', '!=', 'draft')]}" />
                        <field name="father_name"
                               attrs="{'readonly': [('state', 'in', ['done', 'cancelled'])]}" />
                        <field name="contact_phone"
                               attrs="{'readonly': [('state', '!=', 'draft')], 'required': [('state', 'in', ['done', 'cancelled'])]}" />
                        <field name="admission_date" attrs="{'invisible': [('state', '!=', 'draft')]}" />
                        <field name="gender" attrs="{'readonly': [('state', '!=', 'draft')]}" />
                        <field name="state" invisible="1"/>
                    </group>
                </div>
            </sheet>
        </form>
    </field>
</record>
```

<!-- page 3 -->

Q 6. Briefly answer the following questions, all carry equal marks (3 + 3 + 3 + 3 + 3 = 15 Marks)

1) What are the differences between tuple and list in Python?

2) Mention all those points, which distinguish a dictionary from the frozen set in Python.

3) Explain the lambda function?

4) What is the purpose of __init__() function inside Python class.

5) Explain function overloading and function overriding
