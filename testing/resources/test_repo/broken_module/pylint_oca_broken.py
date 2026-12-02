

import openerp

from openerp import api
from openerp.api import one, multi

from odoo import models
from odoo.exceptions import Warning as UserError  # pylint: disable=W0622
from odoo.exceptions import Warning as OtherName  # pylint: disable=W0404
from odoo.exceptions import Warning  # pylint: disable=W0404,W0622
from odoo.exceptions import (AccessError as AE,  # pylint: disable=W0404
                             ValidationError,
                             Warning as UserError2)


class snake_case(object):
    pass


class UseUnusedImport(object):
    def method1(self):
        return UserError, OtherName, Warning, AE, ValidationError, UserError2

    def inherited_method(self):
        # Missing return()
        super(UseUnusedImport, self).inherited_method()

    def inherited_method2(self):
        # Missing return(), however this is a generator.
        for i in super(UseUnusedImport, self).inherited_method2():
            yield i
        yield 1

    def write(self):
        return super(UseUnusedImport, self).write()


class ApiOne(object):
    @api.one
    def copy(self):
        # Missing super()
        pass

    def create(self):
        # Missing super()
        pass

    def write(self):
        # Missing super()
        pass

    def unlink(self):
        # Missing super()
        pass

    def read(self):
        # Missing super()
        pass

    def setUp(self):
        # Missing super()
        pass

    def tearDown(self):
        # Missing super()
        pass

    def default_get(self):
        # Missing super()
        pass


class ModelMissingSuper(models.Model):
    # Reported here, on a model, not on a class sharing the names.
    def copy(self):
        # Missing super()
        pass

    def create(self):
        # Missing super()
        pass

    def write(self):
        # Missing super()
        pass

    def unlink(self):
        # Missing super()
        pass

    def read(self):
        # Missing super()
        pass

    def default_get(self):
        # Missing super()
        pass


class ModelMissingSuperIndirect(ModelMissingSuper):
    # Reported too, the model base is reached through a local class.
    def create(self):
        # Missing super()
        pass


class ModelMissingSuperConditional(models.Model):
    # Reported too, a method defined under an "if" still belongs to the model.
    if True:

        def write(self):
            # Missing super()
            pass


class Response(object):
    # Not a model: a "read" method here does not require super
    def read(self):
        return "stub response"


class One(object):
    @one
    def copy(self):
        return super(One, self).copy()


class OpenerpApiOne(object):
    @openerp.api.one
    def copy(self):
        return super(OpenerpApiOne, self).copy()


class WOApiOne(object):
    # copy without api.one decorator
    def copy(self):
        return super(WOApiOne, self).copy()


class ApiOneMultiTogether(object):

    @api.multi
    @api.one
    def copy(self):
        return super(ApiOneMultiTogether, self).copy()

    @multi
    @one
    def copy2(self):
        return super(ApiOneMultiTogether, self).copy2()

    @openerp.api.multi
    @openerp.api.one
    def copy3(self):
        return super(ApiOneMultiTogether, self).copy3()

# vim:comment vim
