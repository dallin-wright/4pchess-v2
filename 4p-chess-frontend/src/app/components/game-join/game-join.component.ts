import { Component, EventEmitter, Output } from '@angular/core';
import { ExitButtonComponent } from '../../shared/components/exit-button/exit-button.component';

@Component({
  selector: 'app-game-join',
  imports: [ExitButtonComponent],
  templateUrl: './game-join.component.html',
  styleUrl: './game-join.component.scss'
})
export class GameJoinComponent {
  @Output() exit = new EventEmitter<void>();

  onExit() {
    this.exit.emit();
  }
}
