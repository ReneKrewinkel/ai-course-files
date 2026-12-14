import assert from 'node:assert/strict';
import {isValidResult} from './validator.js';
assert.ok(isValidResult({title:'API',explanation:'Uitleg',example:'Voorbeeld',level:'beginner'}));
assert.equal(isValidResult({title:'API'}),false);
assert.equal(isValidResult(null),false);
