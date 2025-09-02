import { Routes } from '@angular/router';
import { GameSelectionComponent } from './components/game-selection/game-selection.component';

export const routes: Routes = [
  { path: '', redirectTo: '/game-selection', pathMatch: 'full' },
  { path: 'game-selection', component: GameSelectionComponent }
];
