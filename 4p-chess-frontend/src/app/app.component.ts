import { Component } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { GameSelectionComponent } from './components/game-selection/game-selection.component';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet],
  templateUrl: './app.component.html',
  styleUrl: './app.component.scss'
})
export class AppComponent {
  title = '4p-chess-frontend';
}
