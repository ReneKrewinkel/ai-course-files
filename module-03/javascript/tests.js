import test from 'node:test';
import assert from 'node:assert/strict';
import {canTransition} from './document-state.js';
import {hasPermission} from './permissions.js';
test('lifecycle',()=>{assert.equal(canTransition('uploaded','indexing'),true);assert.equal(canTransition('uploaded','indexed'),false);assert.equal(canTransition('deleted','indexing'),false);assert.equal(canTransition('unknown','indexed'),false);});
test('permissions',()=>{assert.equal(hasPermission('employee','documents:delete'),false);assert.equal(hasPermission('admin','documents:delete'),true);assert.equal(hasPermission('unknown','questions:create'),false);assert.equal(hasPermission('toString','questions:create'),false);});
